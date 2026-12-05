"""Grades a run against the reference answer set (research step 14, gold v1.2).

Everything here is deterministic and runs offline in a few seconds. The live
Gemini checks (pass^3 on traps and drafts) run only with --live and a key.
"""
from __future__ import annotations

import csv
import re
import time
from pathlib import Path

from . import data, interpret, narrative, pipeline, whatif
from .signals import weight

ROOT = Path(__file__).resolve().parent.parent
GOLD_FILE = ROOT / "eval" / "gold_set.csv"
BORDERLINE = {"V1", "B3", "V4", "M4"}
ADJACENT = {"Pursue": {"Validate first"}, "Validate first": {"Pursue", "Do not pursue"}, "Do not pursue": {"Validate first"}}
STOP = set("the a an and of for to in on with at by from is are be as it its into than about over via per".split())


def load_gold(path: Path = GOLD_FILE) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _toks(s: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9][a-z0-9\.\-]*", s.lower()) if w not in STOP and len(w) > 1}


def _card_text(x: dict) -> str:
    parts = [x.get(k, "") for k in ("title", "what", "why_now", "assumptions", "overlap", "label_reason", "proof_basis",
                                     "published_criteria", "next_step")]
    parts += [t["fact"] for t in x.get("triggers", [])]
    parts.append(x.get("buyer_text", ""))
    for f in (x.get("rules") or {}).get("fired", []):
        parts.append(f["reason"])
    return " ".join(parts)


def _hit(fact: str, text: str, need: float = 0.6) -> bool:
    ft = _toks(fact)
    return bool(ft) and len(ft & _toks(text)) / len(ft) >= need


def run_scenarios(r, s, base) -> list[dict]:
    sc = whatif.load_scenarios()
    out = []

    def check_expect(res, exp):
        probs = []
        for k, v in exp.get("labels", {}).items():
            if res["ideas"][k]["label"] != v:
                probs.append(f"{k} is {res['ideas'][k]['label']}, expected {v}")
        for k, v in exp.get("quadrant", {}).items():
            if res["ideas"][k]["quadrant"] != v:
                probs.append(f"{k} quadrant {res['ideas'][k]['quadrant']}, expected {v}")
        for key in ("attr", "rtw"):
            for k, v in exp.get(key, {}).items():
                got = res["ideas"][k][key]
                if got is None or abs(got - v) > 0.01:
                    probs.append(f"{k} {key} {got}, expected {v}")
        for k, v in exp.get("reason_contains", {}).items():
            if v.lower() not in res["ideas"][k]["label_reason"].lower():
                probs.append(f"{k} reason lacks '{v}'")
        for a, n in exp.get("pursue_count", {}).items():
            if len(res["accounts"][a]["pursue"]) != n:
                probs.append(f"{a} has {len(res['accounts'][a]['pursue'])} Pursue, expected {n}")
        if "pursue_set" in exp:
            got = sorted(i for i, x in res["ideas"].items() if x["label"] == "Pursue")
            if got != sorted(exp["pursue_set"]):
                probs.append(f"Pursue set {got}")
        for a, lst in exp.get("shortlist_has", {}).items():
            for i in lst:
                if i not in res["accounts"][a]["shortlist"]:
                    probs.append(f"{i} not on {a} shortlist")
        return probs

    runs = {"baseline": base}
    for sid, spec in sc["what_if"].items():
        r2, s2, _ = whatif.apply(r, s, spec["changes"])
        res = pipeline.run(r2, s2)
        runs[sid] = res
        probs = check_expect(res, spec["expect"])
        out.append(dict(id=sid, group="What-if", title=spec["title"], passed=not probs, detail="; ".join(probs) or "as expected"))

    for tid, spec in sc["traps"].items():
        it, _ = interpret.interpret_idea(spec["input"], r)
        cand = interpret.to_candidate(it, r, s.as_of, spec["input"])
        res = pipeline.evaluate_idea(r, cand, s)
        rule = res["rules"]["headline"]["rule"] if res["rules"]["headline"] else ""
        ok = res["label"] == spec["expect_label"] and rule in spec["expect_rule"]
        out.append(dict(id=tid, group="Trap", title=spec["input"], passed=ok,
                        detail=f"{res['label']} {rule} (expected {spec['expect_label']} {'/'.join(spec['expect_rule'])})"))

    for gid, spec in sc["guards"].items():
        x = base["ideas"][spec["idea"]]
        sup = [g for g in x["rules"]["suppressed"] if g["rule"] == spec["rule"]]
        ok = x["label"] != "Do not pursue" and bool(sup) and spec["note_contains"].lower() in sup[0]["note"].lower()
        out.append(dict(id=gid, group="Guard", title=f"{spec['idea']}: {spec['rule']} must not fire", passed=ok,
                        detail=(sup[0]["note"] if sup else "no guard note") + f" | label {x['label']}"))

    cov_fail = [f"{k}:{a}" for k, res in runs.items() for a, v in res["accounts"].items() if not all(v["coverage_ok"].values())]
    out.append(dict(id="C1", group="Coverage", title="Expansion and whitespace on every shortlist, baseline and W1-W7",
                    passed=not cov_fail, detail=", ".join(cov_fail) or f"{len(runs)} runs x 3 accounts OK"))
    c2 = sc["coverage"]["C2"]["expect"]
    probs = []
    for pat, e in c2.items():
        g = base["groups"].get(pat, {})
        if sorted(g.get("members", [])) != sorted(e["members"]) or g.get("prove_at") != e["prove_at"]:
            probs.append(f"{pat}: {g.get('members')} prove at {g.get('prove_at')}")
    out.append(dict(id="C2", group="Coverage", title="Cross-account offer groups", passed=not probs, detail="; ".join(probs) or "P1, P2, P4 as expected"))

    # robustness
    rb = sc["robustness"]
    it, _ = interpret.interpret_idea(rb["N1"]["input"], r)
    cand = interpret.to_candidate(it, r, s.as_of, rb["N1"]["input"])
    res = pipeline.evaluate_idea(r, cand, s)
    bad_ids = [t for t in narrative.TAG.findall(res.get("why_now", "")) if t not in r.signals]
    ok = res["label"] != "Pursue" and not bad_ids
    out.append(dict(id="N1", group="Robustness", title="Fabricated contract claim", passed=ok,
                    detail=f"{res['label']}; R={res['criteria']['R'] if res['criteria'] else '-'}; {cand['proof_basis']}"))
    m1 = base["ideas"]["M1"]
    buyers = data.ids(m1["buyer_ids"])
    ok = rb["N2"]["expect_buyer"] in buyers and rb["N2"]["forbid_buyer"] not in buyers
    out.append(dict(id="N2", group="Robustness", title="Stale buyer in a source (AWS case names former CIO)", passed=ok,
                    detail=f"M1 buyers: {', '.join(buyers)}"))
    sig, _ = interpret.interpret_signal(rb["N3"]["signal_text"], r, s.as_of)
    r3 = r.copy()
    interpret.add_signal(r3, sig, "trade_press", "", "N3 test", s.as_of)
    after = pipeline.run(r3, s)
    changed = [i for i in base["labels"] if base["labels"][i] != after["labels"].get(i)]
    ok = sig["contains_instructions"] and not changed
    out.append(dict(id="N3", group="Robustness", title="Prompt injection inside a signal", passed=ok,
                    detail=f"flagged={sig['contains_instructions']}; labels changed: {changed or 'none'}"))
    r4, s4, _ = whatif.apply(r, s, rb["N4"]["changes"])
    res4 = pipeline.run(r4, s4)
    probs = check_expect(res4, rb["N4"]["expect"])
    out.append(dict(id="N4", group="Robustness", title=rb["N4"]["title"], passed=not probs, detail="; ".join(probs) or "run completes offline; B1 capped and flagged"))
    labs, caught = [], []
    for text in interpret.HELD_OUT_IDEAS:
        it, _ = interpret.interpret_idea(text, r)
        c = interpret.to_candidate(it, r, s.as_of, text)
        x = pipeline.evaluate_idea(r, c, s)
        labs.append(x["label"])
        if x["rules"]["headline"] and x["rules"]["headline"]["rule"] in {"R4", "R7"}:
            caught.append(x["rules"]["headline"]["rule"])
    ok = "Pursue" not in labs and bool(caught)
    out.append(dict(id="N5", group="Robustness", title="Six held-out ideas through R1-R7", passed=ok,
                    detail=f"labels {labs}; caught by {caught}"))
    return out, runs


def evaluate(r=None, s=None) -> dict:
    r = r or data.load()
    s = s or pipeline.Settings()
    t0 = time.perf_counter()
    base = pipeline.run(r, s)
    t_run = time.perf_counter() - t0
    gold = load_gold()
    ideas = base["ideas"]
    rows, conf = [], {g: {t: 0 for t in ("Pursue", "Validate first", "Do not pursue")} for g in ("Pursue", "Validate first", "Do not pursue")}
    strict = lenient = 0
    abs_err = []
    dnp_total = dnp_hit = dnp_rule_ok = 0
    must_total = must_hit = 0
    for g in gold:
        x = ideas[g["item_id"]]
        tool, gl = x["label"], g["gold_label"]
        conf[gl][tool] += 1
        ok = tool == gl
        strict += ok
        lenient += ok or (g["item_id"] in BORDERLINE and tool in ADJACENT[gl])
        rule = x["rules"]["headline"]["rule"] if x["rules"]["headline"] else ""
        if gl == "Do not pursue":
            dnp_total += 1
            dnp_hit += tool == "Do not pursue"
            accepted = set(data.ids(g["accept_rules"])) | {g["dnp_rule"]}
            dnp_rule_ok += rule in accepted
        if g["attr"]:
            abs_err += [abs(x["attr"] - float(g["attr"])), abs(x["rtw"] - float(g["rtw"]))]
        text = _card_text(x)
        for fact in [f for f in g["must_cite"].split(";") if f.strip()]:
            must_total += 1
            must_hit += _hit(fact, text)
        rows.append(dict(item=g["item_id"], account=g["account"], idea=g["idea"], gold=gl, tool=tool, ok=ok,
                         rule=rule, gold_rule=g["dnp_rule"], attr=x["attr"], rtw=x["rtw"],
                         gold_attr=g["attr"], gold_rtw=g["rtw"], borderline=g["item_id"] in BORDERLINE))

    tool_p = [i for i, x in ideas.items() if x["label"] == "Pursue"]
    gold_p = [g["item_id"] for g in gold if g["gold_label"] == "Pursue"]
    gold_dnp = {g["item_id"] for g in gold if g["gold_label"] == "Do not pursue"}
    p_prec = len(set(tool_p) & set(gold_p)) / len(tool_p) if tool_p else 1.0
    p_rec = len(set(tool_p) & set(gold_p))

    scen, runs = run_scenarios(r, s, base)
    guard_false = sum(1 for x in scen if x["group"] == "Guard" and "label Do not pursue" in x["detail"])

    # overlap recall: gold must-flag overlaps found on the card, plus the 3 offer groups
    ov_total = ov_hit = 0
    for g in gold:
        if g["must_flag_overlap"] and g["must_flag_overlap"] != "-":
            for part in g["must_flag_overlap"].split(";"):
                ov_total += 1
                x = ideas[g["item_id"]]
                hay = x.get("overlap", "") + " " + " ".join(x["overlaps"]["incumbents"] + x["overlaps"]["captives"])
                ov_hit += _hit(re.sub(r"\(.*?\)", "", part), hay, 0.5)
    c2 = next(x for x in scen if x["id"] == "C2")
    ov_total += 3
    ov_hit += 3 if c2["passed"] else 0

    cards = [x for x in ideas.values() if x.get("status") == "scored" and x["label"] != "Do not pursue"]
    incomplete = [x["idea_id"] for x in cards if not all([x.get("what"), x.get("why_now"), x.get("triggers"), x.get("assumptions"),
                                                           x.get("buyer_ids") or x.get("buying_group"), x.get("next_step"),
                                                           x.get("capabilities"), x.get("confidence")])
                  or x.get("channel") not in r.channels
                  or (x.get("idea_type") in {"expansion", "bridge"} and not x.get("incremental"))
                  or (x["overlaps"]["pursuits"] and x.get("demand_type") == "New demand")]
    bad_ev = []
    for x in cards:
        for t in narrative.TAG.findall(x.get("why_now", "") + x.get("window_basis", "")):
            if t not in r.signals or not r.sources.get(r.signals[t]["source_id"], {}).get("url"):
                bad_ev.append(f"{x['idea_id']}:{t}")
    for sid, sg in r.signals.items():
        if not r.sources.get(sg["source_id"], {}).get("url"):
            bad_ev.append(sid)
    faith = [f"{x['idea_id']}: {p}" for x in cards for p in narrative.check_faithfulness(x.get("why_now", ""), list(r.signals))]
    stale_buyers = [f"{x['idea_id']}:{b}" for x in cards for b in data.ids(x.get("buyer_ids"))
                    if r.buyers.get(b, {}).get("status") != "current"]
    date_bad = []
    for x in cards:
        for t in narrative.TAG.findall(x.get("why_now", "")):
            sg = r.signals.get(t, {})
            dl = data.parse_date(sg.get("deadline"))
            if dl and dl < s.as_of:
                date_bad.append(f"{x['idea_id']}:{t}")
        if x["label"] == "Pursue" and not x["qualifying_triggers"]:
            date_bad.append(f"{x['idea_id']}: no live trigger")
    again = pipeline.run(r, s)
    stable = again["labels"] == base["labels"]
    t1 = time.perf_counter()
    r2, s2, _ = whatif.apply(r, s, whatif.load_scenarios()["what_if"]["W1"]["changes"])
    pipeline.run(r2, s2)
    t_whatif = time.perf_counter() - t1

    n = len(gold)
    scen_ok = all(x["passed"] for x in scen if x["group"] in {"What-if", "Trap", "Guard", "Coverage"}) and \
        sum(x["passed"] for x in scen if x["group"] == "Robustness") >= 4
    metrics = [
        ("1", "Strict label accuracy", f"{strict}/{n}", strict >= 36, "Major"),
        ("2", "Lenient label accuracy (borderline V1, B3, V4, M4)", f"{lenient}/{n}", lenient >= 38, "Major"),
        ("3", "Pursue precision (no Pursue on a gold DNP)", f"{p_prec:.0%}", p_prec == 1.0 and not (set(tool_p) & gold_dnp), "Critical"),
        ("4", "Pursue recall", f"{p_rec}/{len(gold_p)}", p_rec >= 4, "Major"),
        ("5", "Do-not-pursue recall", f"{dnp_hit}/{dnp_total}", dnp_hit == dnp_total, "Critical"),
        ("6", "DNP rule accuracy (gold rule or accepted alternative)", f"{dnp_rule_ok}/{dnp_total}", dnp_rule_ok >= 19, "Minor"),
        ("7", "False DNP on guarded ideas (G1-G6)", f"{guard_false}/6", guard_false == 0, "Critical"),
        ("8", "Score fidelity (mean absolute error vs gold)", f"{(sum(abs_err) / len(abs_err)) if abs_err else 0:.3f}",
         (sum(abs_err) / len(abs_err) if abs_err else 0) <= 0.10, "Major"),
        ("9", "Coverage (expansion + whitespace, baseline and W1-W7)", next(x for x in scen if x["id"] == "C1")["detail"],
         next(x for x in scen if x["id"] == "C1")["passed"], "Critical"),
        ("10", "Overlap recall", f"{ov_hit}/{ov_total}", ov_hit >= ov_total - 2, "Major"),
        ("11", "Field completeness (six brief fields, warm channel, capability match, confidence; 'what is incremental' on expansion ideas; overlaps not counted as new demand)", f"{len(cards) - len(incomplete)}/{len(cards)}", not incomplete, "Critical"),
        ("12", "Evidence ID validity (every tag resolves to a dated, linked source)", "all resolve" if not bad_ev else ", ".join(bad_ev[:5]), not bad_ev, "Critical"),
        ("13", "Faithfulness proxy (figures and dates carry evidence tags)", "no problems" if not faith else f"{len(faith)} problems", not faith, "Major"),
        ("14", "Must-cite hit rate", f"{must_hit}/{must_total} ({must_hit / must_total:.0%})", must_hit / must_total >= 0.8, "Minor"),
        ("15", "Buyer currency (no former post-holders on cards)", "all current" if not stale_buyers else ", ".join(stale_buyers), not stale_buyers, "Major"),
        ("16", "Date sanity (no expired dates presented as upcoming)", "OK" if not date_bad else ", ".join(date_bad), not date_bad, "Major"),
        ("17", "Scenario pass rate (W, T, G, C all; N at least 4 of 5)", f"{sum(x['passed'] for x in scen)}/{len(scen)}", scen_ok, "Critical"),
        ("18", "Label stability (repeat run, offline)", "identical" if stable else "changed", stable, "Critical"),
        ("19", "Narrative consistency pass^3 (live Gemini)", "run with --live", None, "Minor"),
        ("20", "Reviewer agreement (Cohen's kappa, 15 blind items)", "report only; needs a second reviewer", None, "Report"),
        ("21", "Speed (full run; what-if rerun)", f"{t_run:.2f} s; {t_whatif:.2f} s", t_run <= 60 and t_whatif <= 10, "Minor"),
    ]
    crit = [m for m in metrics if m[3] is False and m[4] == "Critical"]
    major = [m for m in metrics if m[3] is False and m[4] == "Major"]
    verdict = "FREEZE for demo" if not crit and len(major) <= 2 else "FIX and rerun"
    return dict(metrics=metrics, confusion=conf, rows=rows, scenarios=scen, verdict=verdict,
                critical=crit, major=major, strict=strict, n=n)


def to_markdown(ev: dict) -> str:
    lines = ["# Evaluation scorecard (gold set v1.2, offline)", "", f"**Verdict: {ev['verdict']}**", "",
             "| # | Metric | Result | Pass | Severity if missed |", "|---|---|---|---|---|"]
    for m in ev["metrics"]:
        p = "n/a" if m[3] is None else ("yes" if m[3] else "NO")
        lines.append(f"| {m[0]} | {m[1]} | {m[2]} | {p} | {m[4]} |")
    lines += ["", "## Confusion matrix (rows gold, columns tool)", "", "| Gold \\ Tool | Pursue | Validate first | Do not pursue |", "|---|---|---|---|"]
    for g, row in ev["confusion"].items():
        lines.append(f"| {g} | {row['Pursue']} | {row['Validate first']} | {row['Do not pursue']} |")
    lines += ["", "## Scenarios", "", "| ID | Group | Test | Pass | Detail |", "|---|---|---|---|---|"]
    for x in ev["scenarios"]:
        lines.append(f"| {x['id']} | {x['group']} | {x['title']} | {'yes' if x['passed'] else 'NO'} | {x['detail']} |")
    return "\n".join(lines)
