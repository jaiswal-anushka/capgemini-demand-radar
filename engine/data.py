"""Loads the research base (data/*.csv) into plain Python structures.

Everything the rules and scores use lives in these files, so a reviewer can
trace any label back to a row and a source link.
"""
from __future__ import annotations

import copy
import csv
import datetime as dt
from dataclasses import dataclass, field
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
AS_OF_DEFAULT = dt.date(2026, 12, 5)


def _accounts_from_csv() -> tuple[list[str], dict]:
    """Accounts come from data/accounts.csv, so another team can add an account without code changes."""
    try:
        with open(DATA_DIR / "accounts.csv", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        return [r["account"] for r in rows], {r["account"]: r["name"] for r in rows}
    except FileNotFoundError:
        return ["VW", "BMW", "Mercedes"], {"VW": "Volkswagen Group", "BMW": "BMW Group", "Mercedes": "Mercedes-Benz Group"}


ACCOUNTS, ACCOUNT_NAMES = _accounts_from_csv()

FILES = ["sources", "signals", "ideas", "themes", "gap_matrix", "proofs", "incumbents", "captives",
         "accounts", "buyers", "channels", "offers", "open_pursuits", "capabilities"]


def parse_date(s: str | None) -> dt.date | None:
    """Accepts YYYY, YYYY-MM or YYYY-MM-DD. Partial dates map to the middle of the period."""
    s = (s or "").strip()
    if not s:
        return None
    try:
        if len(s) == 4:
            return dt.date(int(s), 7, 1)
        if len(s) == 7:
            y, m = s.split("-")
            return dt.date(int(y), int(m), 15)
        return dt.date.fromisoformat(s[:10])
    except ValueError:
        return None


def ids(s: str | None) -> list[str]:
    return [x.strip() for x in (s or "").replace(",", ";").split(";") if x.strip()]


def yes(v) -> bool:
    return str(v or "").strip().lower() in {"yes", "y", "true", "1"}


def num(v, default=None):
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


def months_between(a: dt.date, b: dt.date) -> int:
    """Whole calendar months from a to b (negative if b is earlier)."""
    return (b.year - a.year) * 12 + (b.month - a.month)


@dataclass
class Research:
    sources: dict = field(default_factory=dict)
    signals: dict = field(default_factory=dict)
    ideas: dict = field(default_factory=dict)
    themes: dict = field(default_factory=dict)
    gap: dict = field(default_factory=dict)          # (account, theme) -> row
    proofs: dict = field(default_factory=dict)
    incumbents: dict = field(default_factory=dict)
    captives: dict = field(default_factory=dict)
    accounts: dict = field(default_factory=dict)
    buyers: dict = field(default_factory=dict)
    channels: dict = field(default_factory=dict)
    offers: dict = field(default_factory=dict)
    pursuits: dict = field(default_factory=dict)
    capabilities: dict = field(default_factory=dict)

    def copy(self) -> "Research":
        return copy.deepcopy(self)

    # convenience
    def source_of(self, signal_id: str) -> dict:
        s = self.signals.get(signal_id) or {}
        return self.sources.get(s.get("source_id", ""), {})

    def grade(self, signal_id: str) -> str:
        return self.source_of(signal_id).get("grade", "C")


def _read(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [{k: (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]


def load(data_dir: Path | str = DATA_DIR) -> Research:
    d = Path(data_dir)
    r = Research()
    r.sources = {x["source_id"]: x for x in _read(d / "sources.csv")}
    r.signals = {x["signal_id"]: x for x in _read(d / "signals.csv")}
    r.ideas = {x["idea_id"]: x for x in _read(d / "ideas.csv")}
    r.themes = {x["theme_id"]: x["name"] for x in _read(d / "themes.csv")}
    r.gap = {(x["account"], x["theme_id"]): x for x in _read(d / "gap_matrix.csv")}
    r.proofs = {x["proof_id"]: x for x in _read(d / "proofs.csv")}
    r.incumbents = {x["incumbent_id"]: x for x in _read(d / "incumbents.csv")}
    r.captives = {x["captive_id"]: x for x in _read(d / "captives.csv")}
    r.accounts = {x["account"]: x for x in _read(d / "accounts.csv")}
    r.buyers = {x["buyer_id"]: x for x in _read(d / "buyers.csv")}
    r.channels = {x["channel_id"]: x["name"] for x in _read(d / "channels.csv")}
    r.offers = {x["pattern"]: x for x in _read(d / "offers.csv")}
    r.pursuits = {x["pursuit_id"]: x for x in _read(d / "open_pursuits.csv")}
    if (d / "capabilities.csv").exists():
        r.capabilities = {x["capability_id"]: x for x in _read(d / "capabilities.csv")}
    return r


def validate(r: Research) -> list[str]:
    """Referential checks: every ID used anywhere must resolve. Returns problems."""
    probs = []
    for sid, s in r.signals.items():
        if s["source_id"] not in r.sources:
            probs.append(f"{sid}: unknown source {s['source_id']}")
        if len(s["fact"].split()) > 30:
            probs.append(f"{sid}: fact longer than 30 words")
    for iid, i in r.ideas.items():
        for col in ("trigger_ids", "metric_signal_ids", "decision_point_ids"):
            for s in ids(i.get(col)):
                if s not in r.signals:
                    probs.append(f"{iid}: unknown signal {s} in {col}")
        for p in ids(i.get("proof_ids")):
            if p not in r.proofs:
                probs.append(f"{iid}: unknown proof {p}")
        for b in ids(i.get("buyer_ids")):
            if b not in r.buyers:
                probs.append(f"{iid}: unknown buyer {b}")
        for c in ids(i.get("capability_ids")):
            if c not in r.capabilities:
                probs.append(f"{iid}: unknown capability {c}")
        if i.get("channel") and i["channel"] not in r.channels:
            probs.append(f"{iid}: channel {i['channel']} is not an allowed warm channel")
    for p in r.proofs.values():
        if p["source_id"] not in r.sources:
            probs.append(f"{p['proof_id']}: unknown source")
    return probs
