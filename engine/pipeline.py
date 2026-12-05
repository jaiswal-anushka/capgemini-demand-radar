"""The deterministic part of the workflow:

    rules (R1-R7) -> criteria (U from the decision window, recency cap on R)
    -> quadrant -> ceilings -> label -> MEDDPICC -> rank -> shortlist with
    coverage -> overlaps and offer groups.

Gemini never sets a label or a number. It interprets new inputs (engine/
interpret.py) and drafts text (engine/narrative.py); both feed this pipeline.
"""
from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field

from . import meddpicc, rules, scoring
from .data import ACCOUNTS, AS_OF_DEFAULT, Research, ids, parse_date
from .signals import weight

SHORTLIST_SIZE = 3


@dataclass
class Settings:
    as_of: dt.date = AS_OF_DEFAULT
    threshold: float = scoring.THRESHOLD
    reviewer_meddpicc: dict = field(default_factory=dict)      # idea_id -> {element: 0/1/2}
    label_overrides: dict = field(default_factory=dict)        # idea_id -> (label, reason)


def type_family(t: str) -> set[str]:
    t = (t or "").lower()
    if t == "bridge":
        return {"expansion"}          # strict: a bridge counts as expansion, not whitespace
    return {t} if t in {"expansion", "whitespace"} else set()


def evaluate_idea(r: Research, idea: dict, s: Settings) -> dict:
    res = dict(idea)
    res["rules"] = rules.evaluate(r, idea, s.as_of)
    scored = idea.get("status") in {"scored", "typed"} and idea.get("V")
    crit = scoring.criteria(r, idea, s.as_of) if scored else None
    attr, rtw = scoring.axes(crit) if crit else (None, None)
    quad = scoring.quadrant(attr, rtw, s.threshold)
    qual = scoring.qualifying_triggers(r, idea, s.as_of)
    caps = scoring.ceilings(r, idea, s.as_of) if quad == "Pursue now" else []
    if crit and crit["missing"]:
        caps = caps + [f"Missing score(s): {', '.join(crit['missing'])}"]

    head = res["rules"]["headline"]
    if head:
        label = "Do not pursue"
        reason = f"{head['rule']} {head['name']}: {head['reason']}"
        priority = ""
    elif not scored:
        label = "Validate first"
        why = res["rules"]["notes"] + [f"{g['rule']} suppressed: {g['note']}" for g in res["rules"]["suppressed"]]
        reason = ("Reopened: " + " ".join(why) + " Needs scoring before any pursuit.") if why else "Passed the do-not-pursue checks but has no scores yet."
        priority = "reopened" if why else "unscored"
    elif quad == "Pursue now" and not caps:
        label, reason, priority = "Pursue", "Clears both bars and every ceiling.", "now"
    elif quad == "Pursue now":
        label, reason, priority = "Validate first", "Scores reach Pursue now, but: " + " ".join(caps), "capped"
    else:
        label = "Validate first"
        priority = {"Build access": "find the proof or partner", "Nurture": "wait for a trigger",
                    "Park": "low", "Unscored": "unscored"}.get(quad, "")
        reason = {"Build access": "Attractive, but Capgemini cannot win it yet: one fact or partner is missing.",
                  "Nurture": "Capgemini could win it, but there is no strong enough reason to buy now.",
                  "Park": "Neither axis clears the bar; keep watching for a trigger.",
                  "Unscored": "Not scored."}.get(quad, "")

    tool_label = label
    if idea["idea_id"] in s.label_overrides:
        label, why = s.label_overrides[idea["idea_id"]]
        reason = f"Reviewer override from '{tool_label}': {why}"

    res.update(criteria=crit, attr=attr, rtw=rtw, quadrant=quad, caps=caps, label=label, tool_label=tool_label,
               label_reason=reason, priority=priority, qualifying_triggers=qual)
    res["meddpicc"] = (meddpicc.score(r, idea, s.as_of, qual, s.reviewer_meddpicc.get(idea["idea_id"]))
                       if scored and label != "Do not pursue" else None)
    res["buyers"] = [r.buyers[b] for b in ids(idea.get("buyer_ids")) if b in r.buyers]
    res["buyer_text"] = "; ".join(f"{b['name']}, {b['role']}" for b in res["buyers"])
    res["triggers"] = []
    for sid in ids(idea.get("trigger_ids")):
        sg = r.signals.get(sid)
        if not sg:
            continue
        w, exp = weight(sg, s.as_of)
        src = r.sources.get(sg["source_id"], {})
        res["triggers"].append(dict(signal_id=sid, type=sg["type"], fact=sg["fact"], event_date=sg["event_date"],
                                    deadline=sg.get("deadline", ""), grade=src.get("grade", "C"),
                                    corroborated=bool(sg.get("corroborated_by")), weight=w,
                                    expires=exp.isoformat() if exp else "", url=src.get("url", ""),
                                    publisher=src.get("publisher", ""), qualifies=sid in qual))
    return res


def _overlaps(r: Research, res: dict, by_id: dict) -> dict:
    acct, theme = res.get("account"), res.get("theme_id")
    pursuits = [p for p in r.pursuits.values()
                if res["idea_id"] in ids(p.get("related_ideas")) or (p["account"] == acct and p["theme_id"] == theme and theme)]
    siblings = []
    pat = res.get("pattern", "")
    if pat and pat != "P6":
        siblings = [o["idea_id"] for o in by_id.values() if o.get("pattern") == pat and o["idea_id"] != res["idea_id"]
                    and o["label"] != "Do not pursue" and o.get("status") == "scored"]
    incs = [i["holder"] for i in r.incumbents.values() if i["account"] == acct and i.get("theme_id") == theme and theme]
    caps = [c["captive"] for c in r.captives.values() if c["account"] == acct and c.get("theme_id") == theme and theme]
    return dict(pursuits=pursuits, offer_siblings=siblings, incumbents=incs, captives=caps,
                text=res.get("overlap", ""))


def rank_key(res: dict):
    tot = (res["attr"] or 0) + (res["rtw"] or 0)
    return (scoring.LABEL_ORDER.get(res["label"], 3), scoring.QUADRANT_ORDER.get(res["quadrant"], 4), -tot, res["idea_id"])


def run(r: Research, s: Settings | None = None, extra_ideas: list[dict] | None = None) -> dict:
    s = s or Settings()
    pool = list(r.ideas.values()) + list(extra_ideas or [])
    results = [evaluate_idea(r, i, s) for i in pool]
    by_id = {x["idea_id"]: x for x in results}
    for x in results:
        x["overlaps"] = _overlaps(r, x, by_id)

    accounts = {}
    for a in ACCOUNTS:
        cand = sorted([x for x in results if x["account"] == a and x["label"] != "Do not pursue" and x.get("status") == "scored"],
                      key=rank_key)
        short = cand[:SHORTLIST_SIZE]
        picks = []
        fams = set().union(*(type_family(x["idea_type"]) for x in short)) if short else set()
        for need in ("expansion", "whitespace"):
            if need not in fams:
                extra = next((x for x in cand if need in type_family(x["idea_type"]) and x not in short), None)
                if extra:
                    short.append(extra)
                    picks.append(extra["idea_id"])
                    fams |= type_family(extra["idea_type"])
        for i, x in enumerate(cand, 1):
            x["rank"] = i
        for x in short:
            x["shortlisted"] = True
            x["coverage_pick"] = x["idea_id"] in picks
        accounts[a] = dict(
            shortlist=[x["idea_id"] for x in short],
            coverage_picks=picks,
            coverage_ok={"expansion": "expansion" in fams, "whitespace": "whitespace" in fams},
            pursue=[x["idea_id"] for x in cand if x["label"] == "Pursue"],
            validate=[x["idea_id"] for x in cand if x["label"] == "Validate first"],
            dnp=[x["idea_id"] for x in results if x["account"] == a and x["label"] == "Do not pursue"],
        )
    for x in results:
        x.setdefault("shortlisted", False)
        x.setdefault("coverage_pick", False)
        x.setdefault("rank", None)

    groups = {}
    for pat, off in r.offers.items():
        if pat == "P6":
            continue
        members = [x["idea_id"] for x in results if x.get("pattern") == pat and x.get("status") == "scored"
                   and x["label"] != "Do not pursue"]
        groups[pat] = dict(offer=off["offer"], prove_at=off["prove_at"], sequence=off["sequence"], members=members)

    return dict(ideas=by_id, accounts=accounts, groups=groups, settings=s,
                labels={k: v["label"] for k, v in by_id.items()})


def diff(before: dict, after: dict) -> list[dict]:
    """What changed between two runs (for what-if reruns)."""
    out = []
    for iid, b in before["ideas"].items():
        a = after["ideas"].get(iid)
        if not a:
            continue
        ch = {}
        for k in ("label", "quadrant", "attr", "rtw"):
            if b.get(k) != a.get(k):
                ch[k] = (b.get(k), a.get(k))
        if b.get("shortlisted") != a.get("shortlisted"):
            ch["shortlisted"] = (b.get("shortlisted"), a.get("shortlisted"))
        if ch:
            out.append(dict(idea_id=iid, account=a["account"], title=a["title"], changes=ch,
                            reason=a["label_reason"]))
    for iid, a in after["ideas"].items():
        if iid not in before["ideas"]:
            out.append(dict(idea_id=iid, account=a["account"], title=a["title"], changes={"new": (None, a["label"])},
                            reason=a["label_reason"]))
    return out
