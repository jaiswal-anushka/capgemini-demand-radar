"""What-if reruns: change one fact, rerun the whole pipeline, show what moved.

Scenarios W1-W7 come from research steps 14 and 17. Each change is a plain
data edit on a copy of the research base, so the demo shows the same code path
a reviewer's correction would take.
"""
from __future__ import annotations

import datetime as dt
from pathlib import Path

import yaml

from .data import Research, ids
from .pipeline import Settings

SCENARIO_FILE = Path(__file__).resolve().parent.parent / "eval" / "scenarios.yaml"


def load_scenarios(path: Path = SCENARIO_FILE) -> dict:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def apply(r: Research, s: Settings, changes: list[dict]) -> tuple[Research, Settings, list[str]]:
    """Returns a modified copy of the research and settings plus a log of what changed."""
    r2 = r.copy()
    s2 = Settings(as_of=s.as_of, threshold=s.threshold, reviewer_meddpicc=dict(s.reviewer_meddpicc),
                  label_overrides=dict(s.label_overrides))
    log = []
    for ch in changes or []:
        if "idea" in ch:
            row = r2.ideas[ch["idea"]]
            for k, v in ch.get("set", {}).items():
                log.append(f"{ch['idea']}.{k}: {row.get(k, '')!s} -> {v}")
                row[k] = str(v)
        elif "incumbent" in ch:
            row = r2.incumbents[ch["incumbent"]]
            for k, v in ch.get("set", {}).items():
                log.append(f"{ch['incumbent']}.{k}: {row.get(k, '')!s} -> {v}")
                row[k] = str(v)
        elif "gap" in ch:
            acct, th = ch["gap"]
            row = r2.gap[(acct, th)]
            for k, v in ch.get("set", {}).items():
                log.append(f"gap[{acct},{th}].{k}: {row.get(k, '')!s} -> {v}")
                row[k] = str(v)
        elif "add_signal" in ch:
            sig = dict(ch["add_signal"])
            src = sig.pop("source", {})
            sid = sig["signal_id"]
            r2.sources[src["source_id"]] = {**{"title": "", "publisher": "", "date": "", "url": "", "grade": "B",
                                               "kind": "trade_press", "research_step": "what-if"}, **src}
            sig.setdefault("corroborated_by", "")
            sig.setdefault("unit", "")
            sig.setdefault("deadline", "")
            sig.setdefault("review_status", "what-if")
            r2.signals[sid] = {k: str(v) for k, v in sig.items()}
            for iid in ch.get("link_ideas", []):
                r2.ideas[iid]["trigger_ids"] = ";".join(ids(r2.ideas[iid].get("trigger_ids")) + [sid])
            log.append(f"added signal {sid}: {sig['fact']}")
        elif "settings" in ch:
            for k, v in ch["settings"].items():
                if k == "as_of":
                    v = dt.date.fromisoformat(str(v))
                log.append(f"settings.{k}: {getattr(s2, k)} -> {v}")
                setattr(s2, k, v)
    return r2, s2, log
