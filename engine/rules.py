"""Do-not-pursue rules R1-R7 with false-positive guards (research step 13).

The rules run in order and the first that fires is the headline reason. All
rules are still evaluated so the card can show every reason that applies and
every rule that was checked and suppressed (and why).
"""
from __future__ import annotations

import datetime as dt

from .data import Research, ids, months_between, num, parse_date, yes
from .signals import weight

RULE_NAMES = {
    "R1": "Locked incumbent",
    "R2": "Platform owner delivers it",
    "R3": "Captive or JV scope",
    "R4": "Only trigger is a regulation or a peer's deal",
    "R5": "Window closed or too near",
    "R6": "Staff transfer under a job guarantee",
    "R7": "Payback over 24 months and no named buyer",
}
LOCK_MONTHS = 24


def _matches(rec: dict, idea: dict) -> bool:
    if rec.get("account") != idea.get("account"):
        return False
    if rec.get("unit"):
        return rec["unit"] == idea.get("unit")
    if rec.get("theme_id") and rec["theme_id"] == idea.get("theme_id"):
        sub = rec.get("subtheme", "")
        return not sub or sub == idea.get("subtheme", "")
    return False


def _incumbents(r: Research, idea: dict) -> list[dict]:
    out = [i for i in r.incumbents.values() if _matches(i, idea)]
    t = idea.get("touches_incumbent")
    if t and t in r.incumbents and r.incumbents[t] not in out:
        out.append(r.incumbents[t])
    return out


def _named_buyer(r: Research, idea: dict) -> bool:
    return any(r.buyers.get(b, {}).get("status") == "current" for b in ids(idea.get("buyer_ids")))


def evaluate(r: Research, idea: dict, as_of: dt.date) -> dict:
    fired, suppressed, notes = [], [], []

    def fire(rule, reason, evidence="", reopen=""):
        fired.append(dict(rule=rule, name=RULE_NAMES[rule], reason=reason, evidence=ids(evidence), reopen=reopen))

    def guard(rule, note):
        suppressed.append(dict(rule=rule, name=RULE_NAMES[rule], note=note))

    gb = idea.get("guard_basis", "")

    # R1 locked incumbent / R2 platform owner
    for inc in _incumbents(r, idea):
        end = parse_date(inc.get("contract_end"))
        end_txt = inc.get("contract_end") or "no known end"
        if inc.get("lock_type") in {"contract", "platform_choice"}:
            active = end is None or months_between(as_of, end) > LOCK_MONTHS
            if not active:
                notes.append(f"R1 checked: {inc['holder']} ends {end_txt}, within {LOCK_MONTHS} months, so the door is reopening.")
                continue
            if yes(idea.get("works_on_incumbent")):
                guard("R1", gb or f"Works on {inc['holder']}'s platform; does not replace it.")
            else:
                fire("R1", f"{inc['holder']} holds {inc['scope'].lower()} (lock until {end_txt}).",
                     inc.get("evidence_signal_ids"), inc.get("reopen_watch"))
        elif inc.get("lock_type") == "platform_self_delivery":
            partner_sig = [s["signal_id"] for s in r.signals.values()
                           if s.get("account") == idea.get("account") and yes(s.get("opens_partner_model"))
                           and inc.get("theme_id") in ids(s.get("themes")) and weight(s, as_of)[0] > 0]
            if yes(idea.get("owner_needs_si")):
                guard("R2", gb or "Evidence the platform owner needs SI throughput.")
            elif partner_sig:
                guard("R2", f"Platform owner has opened a partner model ({', '.join(partner_sig)}).")
            else:
                fire("R2", f"{inc['holder']} delivers {inc['scope'].lower()} itself.",
                     inc.get("evidence_signal_ids"), inc.get("reopen_watch"))

    # R3 captive or JV scope
    for cap in r.captives.values():
        if not _matches(cap, idea):
            continue
        tender = [s["signal_id"] for s in r.signals.values()
                  if s.get("account") == idea.get("account") and s.get("type") == "tender"
                  and idea.get("theme_id") in ids(s.get("themes")) and weight(s, as_of)[0] > 0]
        if yes(idea.get("brings_ip_or_bot")):
            guard("R3", gb or f"Brings IP, method or build-operate-transfer that {cap['captive']} lacks.")
        elif tender:
            guard("R3", f"The account is tendering this work externally ({', '.join(tender)}), so {cap['captive']} does not own it.")
        else:
            fire("R3", f"{cap['captive']} exists to do this ({cap['core_scope'].lower()}).", "")

    # R4 regulation or peer only
    stated = ids(idea.get("stated_reason_types"))
    trig = ids(idea.get("trigger_ids"))
    types = stated or [r.signals[s]["type"] for s in trig if s in r.signals]
    regpeer = [t for t in types if t in {"regulation", "peer"}]
    if types and len(regpeer) == len(types):
        fire("R4", "The only 'why now' is a regulation deadline or another company's deal; neither is a buying signal from this account.",
             ";".join(s for s in trig if s in r.signals and r.signals[s]["type"] in {"regulation", "peer"}),
             "When an account-specific trigger appears (budget, buyer, incident)")
    elif regpeer:
        acct = [s for s in trig if s in r.signals and r.signals[s]["type"] not in {"regulation", "peer"}]
        guard("R4", gb if "trigger" in gb.lower() else f"Account-specific triggers as well: {', '.join(acct) or 'stated by user'}.")

    # R5 window closed or too near
    wend = parse_date(idea.get("window_end"))
    if wend and wend < as_of:
        if yes(idea.get("follow_on")):
            guard("R5", gb or "Follow-on need after a decision already made (governance, value, scale).")
        else:
            fire("R5", f"The decision was already made ({wend.isoformat()}); there is no supplier gap.",
                 ";".join(trig), "If a follow-on need appears (governance, value, scale)")
    else:
        near = [s for s in trig if s in r.signals and r.signals[s]["type"] == "regulation"
                and (d := parse_date(r.signals[s].get("deadline"))) and 0 <= (d - as_of).days < 90]
        if near and not yes(idea.get("supplier_gap")):
            fire("R5", "The deadline is less than three months away and buyers are already in delivery.", ";".join(near))
        elif yes(idea.get("follow_on")):
            guard("R5", "Follow-on need after a decision already made (governance, value, scale).")

    # R6 staff transfer under a job guarantee
    acct = r.accounts.get(idea.get("account"), {})
    wf = [s for s in trig if s in r.signals and r.signals[s]["type"] == "workforce"]
    if yes(idea.get("requires_staff_transfer")):
        fire("R6", f"Needs German staff to transfer to Capgemini. {acct.get('job_guarantee', '')}.".replace("..", "."),
             ";".join(wf), "If the job guarantee or works-council agreement changes")
    elif yes(idea.get("removes_work_not_people")) and (idea.get("theme_id") == "T11" or wf):
        guard("R6", gb or "Removes work, not people; voluntary exits only.")

    # R7 long payback and no buyer
    pb = num(idea.get("payback_months"))
    if pb is not None and pb > 24:
        if _named_buyer(r, idea):
            guard("R7", gb or "Named buyer with a stated target.")
        else:
            fire("R7", f"Payback of about {int(pb)} months and no named budget owner.", "")

    order = ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
    fired.sort(key=lambda f: order.index(f["rule"]))
    return dict(fired=fired, suppressed=suppressed, notes=notes,
                headline=fired[0] if fired else None,
                reopened=bool(notes) and not fired)
