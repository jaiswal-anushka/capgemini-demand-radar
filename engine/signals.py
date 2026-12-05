"""Signal taxonomy, grades, decay and urgency (research step 15)."""
from __future__ import annotations

import datetime as dt

from .data import Research, parse_date

# Only these five types can justify "Pursue" (step 15, section 2).
TRIGGER_TYPES = {"leadership", "strategy", "contract", "platform", "workforce"}
CONTEXT_TYPES = {"results", "tender", "hiring", "regulation", "peer"}
ALL_TYPES = TRIGGER_TYPES | CONTEXT_TYPES
TYPE_LABELS = {
    "leadership": "Leadership change", "strategy": "Dated strategy or restructuring decision",
    "contract": "Contract event", "platform": "Platform or vendor choice (follow-on work)",
    "workforce": "Workforce programme", "results": "Results or guidance shift",
    "tender": "Tender or sourcing event", "hiring": "Hiring pattern",
    "regulation": "Regulatory deadline", "peer": "Peer deal or industry benchmark",
}
RECENT_DAYS = 183   # "dated within six months"


def weight(sig: dict, as_of: dt.date) -> tuple[float, dt.date | None]:
    """Decay rules. Returns (weight 0 / 0.5 / 1, expiry date)."""
    t = sig.get("type", "")
    ev = parse_date(sig.get("event_date"))
    dl = parse_date(sig.get("deadline"))
    if t == "leadership" and ev:
        exp = ev + dt.timedelta(days=180)
        if as_of <= ev + dt.timedelta(days=100):
            return 1.0, exp
        return (0.5 if as_of <= exp else 0.0), exp
    if t in {"strategy", "platform", "workforce", "tender"} and dl:
        exp = dl + dt.timedelta(days=90)
        return (1.0 if as_of <= dl else (0.5 if as_of <= exp else 0.0)), exp
    if t == "regulation":
        if dl:
            return (1.0 if as_of <= dl else 0.25), dl
        return 1.0, None
    if t == "contract" and dl:
        return (1.0 if as_of <= dl else 0.0), dl
    if not ev:
        return 0.5, None
    half, exp = ev + dt.timedelta(days=183), ev + dt.timedelta(days=365)
    if as_of <= half:
        return 1.0, exp
    return (0.5 if as_of <= exp else 0.0), exp


def grade_ok_for_pursue(r: Research, sig: dict) -> bool:
    """A-grade, or a B-grade fact corroborated by a second independent dated source."""
    g = r.sources.get(sig.get("source_id", ""), {}).get("grade", "C")
    return g == "A" or (g == "B" and bool(sig.get("corroborated_by")))


def qualifying_trigger(r: Research, sig: dict, account: str, as_of: dt.date) -> tuple[bool, str]:
    """Pursue ceiling test for one signal. Returns (ok, reason if not ok)."""
    if sig.get("type") not in TRIGGER_TYPES:
        return False, f"type '{sig.get('type')}' cannot justify Pursue"
    if sig.get("account") != account:
        return False, "not account-specific"
    if not grade_ok_for_pursue(r, sig):
        return False, "grade below A and not corroborated"
    w, _ = weight(sig, as_of)
    if w <= 0:
        return False, "expired (decay rule)"
    ev = parse_date(sig.get("event_date"))
    if not ev or abs((ev - as_of).days) > RECENT_DAYS:
        return False, "not dated within six months"
    return True, ""


def urgency_from_window(window_end: dt.date | None, as_of: dt.date) -> tuple[int, str]:
    """U from the decision window (step 15): 5 <=3 months, 4 3-6, 3 6-12, 2 >12, 1 undated/closed."""
    if not window_end:
        return 1, "no dated window"
    days = (window_end - as_of).days
    if days < 0:
        return 1, f"window closed {window_end.isoformat()}"
    if days <= 92:
        return 5, f"decision window within 3 months (by {window_end.isoformat()})"
    if days <= 183:
        return 4, f"decision window in 3-6 months (by {window_end.isoformat()})"
    if days <= 365:
        return 3, f"decision window in 6-12 months (by {window_end.isoformat()})"
    return 2, f"decision window more than 12 months away ({window_end.isoformat()})"


def best_window(r: Research, signal_ids: list[str], as_of: dt.date) -> dt.date | None:
    """For new ideas without an analyst window: the nearest live A/B trigger date ahead."""
    best = None
    for sid in signal_ids:
        s = r.signals.get(sid)
        if not s or s.get("type") not in TRIGGER_TYPES:
            continue
        if r.grade(sid) not in {"A", "B"}:
            continue
        w, _ = weight(s, as_of)
        if w <= 0:
            continue
        ev, dl = parse_date(s.get("event_date")), parse_date(s.get("deadline"))
        cand = dl if dl and dl >= as_of else (ev + dt.timedelta(days=100) if s["type"] == "leadership" and ev else None)
        if cand and cand >= as_of and (best is None or cand < best):
            best = cand
    return best
