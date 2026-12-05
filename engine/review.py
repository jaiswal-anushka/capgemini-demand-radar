"""Human review: every accept, edit, override and data flag is logged with a reason.

The log is the audit trail that shows a person, not the model, owns each call.
It also feeds back into the run: overrides change the final label (the tool's
own label is kept alongside), and reviewer MEDDPICC confirmations (2) move an
idea toward 'Qualified opportunity'.
"""
from __future__ import annotations

import csv
import datetime as dt
import io
from pathlib import Path

LOG_COLS = ["timestamp", "reviewer", "idea_id", "action", "field", "before", "after", "reason", "seconds_on_card", "flag"]
ACTIONS = ["accept", "edit", "override", "reopen", "data_flag", "meddpicc", "approve_outreach", "outcome"]
OUTREACH_CHECKS = [
    "Buyer confirmed in role by the account team",
    "Overlap checked with the open-pursuit owner, or none exists",
    "Key assumption on the card checked",
    "Warm channel and sender agreed (no cold email)",
]
OUTCOMES = ["Meeting held", "Qualified (champion and criteria confirmed)", "No interest", "Lost to a competitor",
            "No response after 30 days", "Idea wrong (data issue)"]
RUBBER_STAMP_SECONDS = 30


def entry(reviewer: str, idea_id: str, action: str, field: str = "", before: str = "", after: str = "",
          reason: str = "", seconds: float | None = None) -> dict:
    if action not in ACTIONS:
        raise ValueError(f"unknown action {action}")
    if action in {"override", "reopen", "data_flag"} and not reason.strip():
        raise ValueError("A reason is required for overrides, reopens and data flags.")
    flag = "possible rubber stamp (<30 s on card)" if seconds is not None and seconds < RUBBER_STAMP_SECONDS and action == "accept" else ""
    return dict(timestamp=dt.datetime.now().isoformat(timespec="seconds"), reviewer=reviewer or "anonymous",
                idea_id=idea_id, action=action, field=field, before=str(before), after=str(after), reason=reason,
                seconds_on_card="" if seconds is None else f"{seconds:.0f}", flag=flag)


def to_settings(log: list[dict]) -> tuple[dict, dict]:
    """Turns the log into label overrides and reviewer MEDDPICC values (latest entry wins)."""
    overrides, med = {}, {}
    for e in log:
        if e["action"] in {"override", "reopen"} and e["field"] == "label":
            overrides[e["idea_id"]] = (e["after"], e["reason"])
        elif e["action"] == "accept" and e["idea_id"] in overrides and e["field"] == "label":
            overrides.pop(e["idea_id"], None)
        elif e["action"] == "meddpicc":
            med.setdefault(e["idea_id"], {})[e["field"]] = int(e["after"])
    return overrides, med


def to_csv(log: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=LOG_COLS)
    w.writeheader()
    w.writerows(log)
    return buf.getvalue()


def save(log: list[dict], path: Path) -> None:
    path.write_text(to_csv(log), encoding="utf-8")


def load(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def approved(log: list[dict]) -> list[str]:
    return list(dict.fromkeys(e["idea_id"] for e in log if e["action"] == "approve_outreach"))


def outcomes(log: list[dict]) -> dict:
    """Latest recorded outcome per idea."""
    out = {}
    for e in log:
        if e["action"] == "outcome":
            out[e["idea_id"]] = e["after"]
    return out


CRM_COLS = ["account", "idea_id", "opportunity_name", "demand_type", "stage", "label", "confidence",
            "decision_window_end", "value_class", "capabilities", "next_step", "channel", "partner", "meddpicc_score",
            "meddpicc_detail", "evidence_links", "basis"]


def crm_rows(results: dict, r, accepted_only: list[str] | None = None) -> list[dict]:
    rows = []
    for iid, x in results["ideas"].items():
        if x["label"] == "Do not pursue" or x.get("status") not in {"scored", "typed"}:
            continue
        if accepted_only is not None and iid not in accepted_only:
            continue
        m = x.get("meddpicc") or {}
        links = []
        for t in x.get("triggers", []):
            if t["url"]:
                links.append(f"{t['signal_id']} {t['url']}")
        rows.append(dict(account=x["account"], idea_id=iid, opportunity_name=f"{x['account']} - {x['title']}",
                         demand_type=x.get("demand_type", "") + ("" if x.get("demand_type") == "New demand"
                                                                   else " (add incremental scope to that pursuit; do not count as new demand)"),
                         stage=m.get("stage", "Idea"), label=x["label"],
                         confidence=(x.get("confidence") or {}).get("level", ""),
                         decision_window_end=x.get("window_end", ""), value_class=x.get("value_class", ""),
                         capabilities="; ".join(f"{c} {r.capabilities[c]['offer']}" for c in x.get("capabilities", []) if c in r.capabilities),
                         next_step=x.get("next_step", ""),
                         channel=r.channels.get(x.get("channel", ""), ""), partner=x.get("partner", ""),
                         meddpicc_score=m.get("score", ""), meddpicc_detail="; ".join(f"{k}={v}" for k, v in (m.get("elements") or {}).items()),
                         evidence_links=" | ".join(links), basis="Tool pre-qualification; not a qualified forecast until Champion and Decision criteria are confirmed"))
    return rows
