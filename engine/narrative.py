"""Gemini drafts the narrative fields of an idea card from stored facts only.

- The prompt carries short facts (30 words or fewer) and roles, never article
  text and never people's names; names are added back by code from buyers.csv.
- evidence_ids is an enum of the signal IDs attached to this idea, so Gemini
  cannot cite a source it was not given.
- Every sentence that contains a number or a date must end with an [ID] tag
  that is in the allowed set; check_faithfulness() enforces this on every draft.
- Without a key (or on any error) the card keeps the analyst's text from
  ideas.csv, so the demo never depends on the API.
"""
from __future__ import annotations

import re

from .data import Research, ids

SYSTEM = """You write sales idea cards for a Capgemini account team. Use ONLY the facts provided.
Every sentence that contains a number, a date or a percentage must end with the ID of the fact it comes
from in square brackets, e.g. [VW-S05]. Do not mention people's names; refer to roles. Do not invent
contracts, figures or dates. Next steps must use one of the warm channels listed; never suggest cold email.
Plain, specific English. No hype."""

TAG = re.compile(r"\[([A-Z]+-S\d+|NEW-S\d+|WIF-S\d+)\]")


def schema(allowed: list[str], channels: list[str]) -> dict:
    return {
        "type": "object",
        "properties": {
            "what": {"type": "string"},
            "why_now": {"type": "string"},
            "assumptions": {"type": "string"},
            "next_step": {"type": "string"},
            "channel": {"type": "string", "enum": channels},
            "proof_offer": {"type": "string"},
            "discovery_questions": {"type": "array", "items": {"type": "string"}},
            "evidence_ids": {"type": "array", "items": {"type": "string", "enum": allowed or ["none"]}},
        },
        "required": ["what", "why_now", "assumptions", "next_step", "channel", "proof_offer",
                     "discovery_questions", "evidence_ids"],
    }


def facts_for(r: Research, res: dict) -> tuple[str, list[str]]:
    allowed = []
    lines = []
    for col in ("trigger_ids", "metric_signal_ids", "decision_point_ids"):
        for sid in ids(res.get(col)):
            if sid in r.signals and sid not in allowed:
                allowed.append(sid)
                s = r.signals[sid]
                lines.append(f"[{sid}] ({s['type']}, {s['event_date']}, grade {r.grade(sid)}): {s['fact']}")
    roles = [r.buyers[b]["role"] for b in ids(res.get("buyer_ids")) if b in r.buyers and r.buyers[b]["status"] == "current"]
    proofs = [r.proofs[p]["what"] for p in ids(res.get("proof_ids")) if p in r.proofs]
    zeros = [k for k, v in (res.get("meddpicc") or {}).get("elements", {}).items() if v == 0]
    ctx = "\n".join([
        f"ACCOUNT: {res['account']}  IDEA: {res['title']}  THEME: {r.themes.get(res.get('theme_id'), '')}",
        f"LABEL (set by code, do not change): {res['label']}  REASON: {res['label_reason']}",
        "FACTS:", *lines,
        "CAPGEMINI PROOF: " + ("; ".join(proofs) or "none at this account"),
        "BUYER ROLES: " + ("; ".join(roles) or "not named"),
        "OVERLAPS: " + (res.get("overlap") or "none recorded"),
        "ASSUMPTIONS TO KEEP: " + (res.get("assumptions") or ""),
        "MEDDPICC ELEMENTS STILL UNKNOWN (write one discovery question each): " + ", ".join(zeros),
        "ANALYST DRAFT OF WHAT: " + (res.get("what") or ""),
    ])
    return ctx, allowed


def check_faithfulness(text: str, allowed: list[str]) -> list[str]:
    """Cheap proxy from step 14: sentences with numbers or dates must carry a valid tag."""
    problems = []
    for sent in re.split(r"(?<=[.!?])\s+", text or ""):
        tags = TAG.findall(sent)
        bad = [t for t in tags if t not in allowed]
        if bad:
            problems.append(f"Unknown evidence ID {', '.join(bad)} in: {sent[:80]}")
        if re.search(r"\d", re.sub(TAG, "", sent)) and not tags:
            problems.append(f"Untagged figure or date: {sent[:80]}")
    return problems


def analyst_card(res: dict) -> dict:
    return dict(what=res.get("what", ""), why_now=res.get("why_now", ""), assumptions=res.get("assumptions", ""),
                next_step=res.get("next_step", ""), channel=res.get("channel", ""), proof_offer=res.get("proof_offer", ""),
                discovery_questions=(res.get("meddpicc") or {}).get("questions", []),
                evidence_ids=ids(res.get("trigger_ids")), source="analyst (research steps 8-17)", problems=[])


def draft(r: Research, res: dict, llm=None) -> dict:
    if llm is None or res.get("label") == "Do not pursue":
        return analyst_card(res)
    ctx, allowed = facts_for(r, res)
    try:
        out = llm.generate(SYSTEM, ctx, schema(allowed, list(r.channels)))
    except Exception as exc:  # noqa: BLE001
        card = analyst_card(res)
        card["source"] = f"analyst text (Gemini unavailable: {str(exc)[:80]})"
        return card
    card = {k: out.get(k, "") for k in ("what", "why_now", "assumptions", "next_step", "channel", "proof_offer")}
    if card["channel"] not in r.channels:
        card["channel"] = res.get("channel", "client_contact")
    card["discovery_questions"] = [str(q) for q in out.get("discovery_questions", [])][:5]
    card["evidence_ids"] = [e for e in out.get("evidence_ids", []) if e in allowed]
    card["problems"] = check_faithfulness(card["why_now"] + " " + card["what"], allowed)
    for name in [b["name"] for b in r.buyers.values()]:
        for k in ("why_now", "what", "next_step"):
            if name in card[k]:
                card["problems"].append(f"Named a person ({name}); names come only from buyers.csv")
    card["source"] = f"AI-drafted by {llm.model}" + (" (cached)" if llm.last_from_cache else "")
    return card
