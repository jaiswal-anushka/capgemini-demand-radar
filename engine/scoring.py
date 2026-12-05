"""Two-axis scoring, quadrants, labels and ceilings (research steps 12, 15, 17).

Attractiveness = mean(U, V, P); Right to win = mean(R, A). Pursue needs both
at or above the threshold (3.25 by default) and must pass every ceiling.
"""
from __future__ import annotations

import datetime as dt

from .data import Research, ids, num, parse_date, yes
from .signals import qualifying_trigger, urgency_from_window

THRESHOLD = 3.25
PROOF_RECENCY_DAYS = 730
PRESENCE_TO_R = {"named": 5.0, "adjacent_at_account": 4.0, "adjacent_or_partner": 3.0,
                 "elsewhere": 2.0, "unverified": 1.5, "none": 1.0}
ACCESS_TO_A = {"open": 5.0, "contested_dated_opening": 4.0, "contested": 3.0, "captive": 2.0, "locked": 1.0}
QUADRANT_ORDER = {"Pursue now": 0, "Build access": 1, "Nurture": 2, "Park": 3}
LABEL_ORDER = {"Pursue": 0, "Validate first": 1, "Do not pursue": 2}


def payback_to_p(months: float | None) -> float | None:
    if months is None:
        return None
    if months <= 12:
        return 5.0
    if months <= 24:
        return 3.0
    return 1.0


def proof_recency(r: Research, idea: dict, R: float, as_of: dt.date) -> tuple[float, str]:
    """R above 3 needs account proof dated within 24 months, or account-team confirmation."""
    if R is None or R <= 3 or yes(idea.get("proof_confirmed")):
        return R, ""
    dates = [parse_date(r.proofs[p]["proof_date"]) for p in ids(idea.get("proof_ids"))
             if p in r.proofs and r.proofs[p]["account"] == idea.get("account")]
    dates = [d for d in dates if d]
    if dates and (as_of - max(dates)).days <= PROOF_RECENCY_DAYS:
        return R, ""
    return 3.0, "Proof older than 24 months and not confirmed by the account team: R capped at 3 (proof-recency rule)."


def criteria(r: Research, idea: dict, as_of: dt.date) -> dict:
    """Returns U, V, P, R, A with the basis for each, after rules that derive or cap them."""
    out, notes, missing = {}, [], []
    w = parse_date(idea.get("window_end"))
    U, ubasis = urgency_from_window(w, as_of)
    out["U"] = float(U)
    out["U_basis"] = f"{ubasis}. {idea.get('window_basis', '')}".strip()
    for k in ("V", "P", "R", "A"):
        v = num(idea.get(k))
        if v is None:
            missing.append(k)
        out[k] = v
    out["V_basis"] = f"{idea.get('value_class', '')}: {idea.get('value_basis', '')}".strip(": ")
    out["P_basis"] = f"payback about {idea.get('payback_months', '?')} months"
    out["R_raw"] = out["R"]
    out["R"], rnote = proof_recency(r, idea, out["R"], as_of)
    if rnote:
        notes.append(rnote)
    out["R_basis"] = idea.get("proof_basis", "")
    out["A_basis"] = idea.get("access_basis", "")
    out["notes"], out["missing"] = notes, missing
    return out


def axes(c: dict) -> tuple[float | None, float | None]:
    if any(c.get(k) is None for k in ("U", "V", "P", "R", "A")):
        return None, None
    attr = round((c["U"] + c["V"] + c["P"]) / 3, 2)
    rtw = round((c["R"] + c["A"]) / 2, 2)
    return attr, rtw


def quadrant(attr: float | None, rtw: float | None, thr: float = THRESHOLD) -> str:
    if attr is None or rtw is None:
        return "Unscored"
    if attr >= thr and rtw >= thr:
        return "Pursue now"
    if attr >= thr:
        return "Build access"
    if rtw >= thr:
        return "Nurture"
    return "Park"


def ceilings(r: Research, idea: dict, as_of: dt.date) -> list[str]:
    """Reasons that cap a 'Pursue now' idea at 'Validate first'."""
    caps = []
    acct = r.accounts.get(idea.get("account"), {})
    ceiling = num(acct.get("payback_ceiling_months"))
    pb = num(idea.get("payback_months"))
    if ceiling and (pb is None or pb > ceiling):
        caps.append(f"{idea['account']} payback ceiling: {int(ceiling)} months (payback here about {int(pb) if pb else '?'} months).")
    trig = ids(idea.get("trigger_ids"))
    ok = [s for s in trig if s in r.signals and qualifying_trigger(r, r.signals[s], idea.get("account"), as_of)[0]]
    if not ok:
        caps.append("No A-grade (or corroborated), account-specific trigger dated within six months.")
    cell = r.gap.get((idea.get("account"), idea.get("theme_id")))
    if cell is not None and not all(cell.get(k) for k in ("need", "presence", "access")):
        caps.append("Data gap: the gap-matrix cell for this account and theme is incomplete.")
    if idea.get("status") == "typed":
        caps.append("New idea: value and payback are defaults until a reviewer confirms them.")
    if idea.get("reviewer_cap"):
        caps.append(f"Reviewer downgrade: {idea['reviewer_cap']}")
    return caps


def qualifying_triggers(r: Research, idea: dict, as_of: dt.date) -> list[str]:
    return [s for s in ids(idea.get("trigger_ids"))
            if s in r.signals and qualifying_trigger(r, r.signals[s], idea.get("account"), as_of)[0]]
