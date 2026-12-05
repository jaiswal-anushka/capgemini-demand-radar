"""Outside-in MEDDPICC pre-qualification (research step 16).

Each element scores 0 (unknown) or 1 (hypothesis backed by public evidence)
from data. Only a person can award 2 (confirmed by the account team).
"""
from __future__ import annotations

import datetime as dt

from .data import Research, ids, num
from .signals import weight

ELEMENTS = [
    ("metrics", "Metrics"), ("economic_buyer", "Economic buyer"), ("decision_criteria", "Decision criteria"),
    ("decision_process", "Decision process"), ("paper_process", "Paper process"), ("pain", "Identify pain"),
    ("champion", "Champion"), ("competition", "Competition"),
]
GENERIC_Q = {
    "metrics": "Which number will your board use to call this a success in 12 months?",
    "economic_buyer": "Whose budget does this come from, and who signs above the approval threshold?",
    "decision_criteria": "What will make you choose one approach over another: speed, cost, risk or reuse?",
    "decision_process": "Walk me through what happens between now and a signed order.",
    "paper_process": "Can this run under an existing framework, or is it a new tender?",
    "pain": "What happens if this is not fixed by the deadline?",
    "champion": "Who inside would personally gain if this succeeds, and will they take it to the budget owner?",
    "competition": "Who else are you talking to, and what happens if you do nothing?",
}


def score(r: Research, idea: dict, as_of: dt.date, qualifying: list[str], reviewer: dict | None = None) -> dict:
    reviewer = reviewer or {}
    acct = idea.get("account")
    cell = r.gap.get((acct, idea.get("theme_id")), {})
    el, why = {}, {}

    m = ids(idea.get("metric_signal_ids"))
    el["metrics"], why["metrics"] = (1, f"Quantified target: {', '.join(m)}") if m else (0, "No quantified public target")

    buyers = [r.buyers[b] for b in ids(idea.get("buyer_ids")) if b in r.buyers and r.buyers[b]["status"] == "current"]
    el["economic_buyer"], why["economic_buyer"] = ((1, f"Candidate: {buyers[0]['role']}") if buyers else (0, "No current buyer named"))

    dc = idea.get("published_criteria", "")
    el["decision_criteria"], why["decision_criteria"] = (1, dc) if dc else (0, "Not public")

    dp = [s for s in ids(idea.get("decision_point_ids")) if s in r.signals and weight(r.signals[s], as_of)[0] > 0]
    el["decision_process"], why["decision_process"] = ((1, f"Dated decision point: {', '.join(dp)}") if dp else (0, "No dated decision point found"))

    vehicles = [p for p in ids(idea.get("proof_ids")) if p in r.proofs and r.proofs[p]["account"] == acct
                and (r.proofs[p]["vehicle_status"] == "current" or idea.get("proof_confirmed"))]
    el["paper_process"], why["paper_process"] = ((1, f"Existing contract vehicle: {', '.join(vehicles)}") if vehicles
                                                 else (0, "No confirmed Capgemini contract vehicle"))

    pain = bool(qualifying) and cell.get("need") == "High"
    el["pain"], why["pain"] = ((1, f"A-grade trigger on a high-need theme ({', '.join(qualifying)})") if pain
                               else (0, "No qualifying trigger on a high-need theme"))

    el["champion"], why["champion"] = 0, "Never scored from outside; only the account team can confirm"

    comp = idea.get("overlap", "")
    el["competition"], why["competition"] = ((1, comp) if comp else (0, "No incumbent, partner or captive recorded"))

    for k, v in reviewer.items():          # a person can confirm an element (2)
        if k in el and v in (0, 1, 2):
            el[k] = v
            why[k] = f"Set by reviewer to {v}"

    total = sum(1 for v in el.values() if v >= 1)
    if el["champion"] == 2 and el["decision_criteria"] == 2 and total >= 6:
        stage = "Qualified opportunity"
    elif total >= 6 and el["economic_buyer"] and el["pain"]:
        stage = "Strongly pre-qualified"
    elif total >= 4 and el["economic_buyer"] and el["pain"]:
        stage = "Pre-qualified"
    else:
        stage = "Idea"

    specific = [q for q in (idea.get("discovery_questions") or "").split("|") if q.strip()]
    questions = list(specific)
    for k, _ in ELEMENTS:
        if el[k] == 0 and len(questions) < 5:
            q = GENERIC_Q[k]
            if q not in questions:
                questions.append(q)
    return dict(elements=el, why=why, score=total, stage=stage, questions=questions)
