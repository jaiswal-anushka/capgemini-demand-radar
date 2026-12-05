"""Grade the tool against the reference answer set.

    python eval/run_eval.py            # offline, deterministic, a few seconds
    python eval/run_eval.py --live     # also runs the Gemini checks three times each (needs GEMINI_API_KEY)

Writes eval/scorecard.md and exits with code 1 if any critical metric fails.
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine import data, evaluate, interpret, narrative, pipeline, whatif  # noqa: E402


def live_checks(trials: int = 3) -> list[str]:
    from engine.llm import GeminiJSON
    key = os.environ.get("GEMINI_API_KEY", "")
    if not key:
        return ["Live checks skipped: set GEMINI_API_KEY."]
    llm = GeminiJSON(key, os.environ.get("GEMINI_MODEL") or None)
    r, s = data.load(), pipeline.Settings()
    base = pipeline.run(r, s)
    sc = whatif.load_scenarios()
    lines = [f"Live checks with {llm.model}, {trials} trials each (pass^{trials}: every trial must pass)."]
    for tid, spec in sc["traps"].items():
        ok = 0
        for i in range(trials):
            it, note = interpret.interpret_idea(spec["input"], r, llm if i == 0 else _nocache(llm))
            x = pipeline.evaluate_idea(r, interpret.to_candidate(it, r, s.as_of, spec["input"]), s)
            rule = x["rules"]["headline"]["rule"] if x["rules"]["headline"] else ""
            ok += x["label"] == spec["expect_label"] and rule in spec["expect_rule"]
        lines.append(f"- {tid}: {ok}/{trials} {'PASS' if ok == trials else 'FAIL'} ({spec['input']})")
    cards = [i for i in ("M1", "B1", "B2", "V2", "V1", "V3", "B3", "M3", "M2", "M4")]
    clean = 0
    for iid in cards:
        good = 0
        for i in range(trials):
            d = narrative.draft(r, base["ideas"][iid], llm if i == 0 else _nocache(llm))
            good += not d["problems"]
        clean += good == trials
        lines.append(f"- Draft {iid}: {good}/{trials} trials passed the evidence check")
    lines.append(f"Narrative consistency pass^{trials}: {clean}/{len(cards)} cards")
    return lines


class _nocache:
    """Forces a fresh call (no disk cache) for repeat trials."""

    def __init__(self, llm):
        self.llm, self.model, self.last_from_cache = llm, llm.model, False

    def generate(self, system, prompt, schema=None, **_):
        return self.llm.generate(system, prompt, schema, use_cache=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true")
    a = ap.parse_args()
    ev = evaluate.evaluate()
    md = evaluate.to_markdown(ev)
    if a.live:
        md += "\n\n## Live Gemini checks\n\n" + "\n".join(live_checks())
    out = ROOT / "eval" / "scorecard.md"
    out.write_text(md, encoding="utf-8")
    for m in ev["metrics"]:
        mark = "n/a " if m[3] is None else ("PASS" if m[3] else "FAIL")
        print(f"{mark}  {m[0]:>2}. {m[1]}: {m[2]}")
    print(f"\nVerdict: {ev['verdict']}   (scorecard written to {out.relative_to(ROOT)})")
    sys.exit(1 if ev["critical"] else 0)


if __name__ == "__main__":
    main()
