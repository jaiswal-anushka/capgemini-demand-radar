"""Thin wrapper around the Gemini API that returns schema-checked JSON.

- Picks the newest stable Gemini Flash model the key can use, unless
  GEMINI_MODEL is set. (Gemini 2.5 models were shut down on 16 Oct 2026, so
  hard-coding a model name is fragile.)
- Uses structured output (a JSON schema), temperature 0 and a fixed seed.
  Nothing downstream depends on Gemini being reproducible: labels are code.
- Caches responses on disk keyed by model + prompt, so a rerun with the same
  inputs is instant and a dropped connection mid-demo can fall back to the last
  real answer for the same inputs.
"""
from __future__ import annotations

import hashlib
import json
import re
import time
from pathlib import Path

CACHE_DIR = Path(__file__).resolve().parent.parent / ".cache"
FALLBACK_MODEL = "gemini-flash-latest"
_EXCLUDE = ("tts", "image", "live", "audio", "embedding", "transcribe", "thinking", "exp", "computer")


class LLMError(RuntimeError):
    pass


def _version_key(name: str) -> tuple:
    m = re.search(r"gemini-(\d+)(?:\.(\d+))?-flash(-lite)?", name)
    if not m:
        return (0, 0, 0)
    return (int(m.group(1)), int(m.group(2) or 0), 0 if m.group(3) else 1)


def pick_flash_model(names: list[str]) -> str | None:
    """Newest stable 'gemini-X.Y-flash' (prefers Flash over Flash-Lite); previews only as a fallback."""
    clean = [n.split("/")[-1] for n in names]
    flash = [n for n in clean if "flash" in n and not any(x in n for x in _EXCLUDE)]
    stable = [n for n in flash if re.fullmatch(r"gemini-\d+(\.\d+)?-flash(-lite)?", n)]
    pool = stable or [n for n in flash if re.match(r"gemini-\d", n)]
    if not pool:
        return None
    return sorted(pool, key=_version_key)[-1]


def extract_json(text: str) -> dict:
    text = (text or "").strip()
    fenced = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if fenced:
        text = fenced.group(1).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start != -1 and end > start:
            return json.loads(text[start:end + 1])
        raise


class GeminiJSON:
    """Calls Gemini and returns a dict. Raises LLMError with a readable message."""

    def __init__(self, api_key: str, model: str | None = None, temperature: float = 0.0):
        if not api_key:
            raise LLMError("No Gemini API key configured.")
        try:
            from google import genai
        except ImportError as exc:  # pragma: no cover
            raise LLMError("google-genai is not installed. Run: pip install -r requirements.txt") from exc
        self.client = genai.Client(api_key=api_key)
        self.temperature = temperature
        self.model = model or self._resolve_model()
        self.last_from_cache = False
        self.calls = 0

    def _resolve_model(self) -> str:
        try:
            names = []
            for m in self.client.models.list():
                actions = getattr(m, "supported_actions", None) or []
                if not actions or "generateContent" in actions:
                    names.append(m.name)
            return pick_flash_model(names) or FALLBACK_MODEL
        except Exception:
            return FALLBACK_MODEL

    def _cache_path(self, system: str, prompt: str, schema: dict | None) -> Path:
        key = f"{self.model}\n{self.temperature}\n{system}\n{prompt}\n{json.dumps(schema, sort_keys=True)}"
        return CACHE_DIR / f"{hashlib.sha256(key.encode()).hexdigest()[:24]}.json"

    def generate(self, system: str, prompt: str, schema: dict | None = None, *, use_cache: bool = True,
                 retries: int = 3) -> dict:
        path = self._cache_path(system, prompt, schema)
        if use_cache and path.exists():
            self.last_from_cache = True
            return json.loads(path.read_text())
        self.last_from_cache = False
        from google.genai import types
        cfg = dict(system_instruction=system, temperature=self.temperature, seed=7,
                   response_mime_type="application/json")
        if schema:
            cfg["response_json_schema"] = schema
        config = types.GenerateContentConfig(**cfg)
        last_err: Exception | None = None
        ask = prompt
        for attempt in range(retries):
            try:
                self.calls += 1
                resp = self.client.models.generate_content(model=self.model, contents=ask, config=config)
                data = extract_json(resp.text)
                CACHE_DIR.mkdir(exist_ok=True)
                path.write_text(json.dumps(data, indent=2))
                return data
            except json.JSONDecodeError as exc:
                last_err = exc
                ask = prompt + "\n\nYour previous answer was not valid JSON. Return ONLY the JSON object."
            except Exception as exc:  # API or network errors
                last_err = exc
                msg = str(exc)
                if "response_json_schema" in msg or "Unknown name" in msg:
                    config = types.GenerateContentConfig(system_instruction=system, temperature=self.temperature,
                                                         response_mime_type="application/json")
                    continue
                if any(x in msg for x in ("429", "RESOURCE_EXHAUSTED", "503", "UNAVAILABLE")):
                    time.sleep(3 * (attempt + 1))
                    continue
                if "404" in msg and self.model != FALLBACK_MODEL:
                    self.model = FALLBACK_MODEL
                    continue
                break
        if path.exists():
            self.last_from_cache = True
            return json.loads(path.read_text())
        raise LLMError(f"Gemini call failed ({type(last_err).__name__}): {str(last_err)[:300]}")
