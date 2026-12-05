# Automotive Account Demand Radar

A working prototype that uses AI to generate demand in Capgemini's existing automotive accounts:
**Volkswagen Group, BMW Group and Mercedes-Benz Group**. It turns public signals into a short,
ranked list of expansion and whitespace ideas per account. Each idea is labelled **Pursue**,
**Validate first** or **Do not pursue**, and each card says what, why now, evidence,
assumptions, buyer and next step.

Design principle: **AI reads, rules decide, people approve.**

| Step | Who | What happens |
|---|---|---|
| 1. Research base | Analyst | 52 dated signals, 76 graded sources, a 13-theme gap matrix, incumbents, captives, Capgemini proof, buyers and account rules (`data/`) |
| 2. Interpret | **Gemini** | A typed idea becomes structured facts: account, theme, offer, the reason it gives, the stored signals it relies on, and the flags the rules need. A pasted news item becomes a signal record. Gemini also drafts card text from stored facts. |
| 3. Decide | Code | Seven do-not-pursue rules with guards, two-axis scoring, ceilings, coverage, offer grouping, outside-in MEDDPICC (`engine/`) |
| 4. Approve | Person | Accept, edit or override each card, with a reason. Approve for outreach only after a four-item checklist. Record the outcome. Every action is logged (`review_log.csv`). |

## What each idea card shows

- **What to sell**, and the **Capgemini capability matched** from a 19-row catalogue
  (`data/capabilities.csv`: offer, assets, best proof, typical buyer, source link).
- **What is incremental** (expansion ideas): what it builds on, what it adds, and why that
  matters to the client.
- **Demand type**: *New demand*, or *Adds to open pursuit OP-…*. An idea that overlaps an open
  pursuit is routed to that pursuit as incremental scope and is **not counted as new demand**.
- **Why now** with dated, linked evidence; **assumptions to test**; **buyer by role**; **next step**
  through a warm channel.
- **Evidence confidence** (High / Medium / Low from four checks: a fresh A-grade trigger, current
  Capgemini proof at the account, a buyer confirmed in the last 90 days, a dated decision point)
  and a **What is missing** list.
- **Rules trace**, scores with their basis, and an outside-in MEDDPICC panel with discovery questions.

## From idea to pipeline

1. **Hypothesis** (Validate first, or Pursue not yet approved): nothing goes to a client.
2. **Approve for outreach**: the button stays disabled until a person ticks four checks: buyer
   confirmed in role; overlap checked with the pursuit owner; key assumption checked; warm
   channel and sender agreed.
3. **Record the outcome**: meeting held, qualified (champion and criteria confirmed), no
   interest, lost to a competitor, no response after 30 days, or idea wrong (data issue).
4. **Export** approved ideas only, as a CRM-ready CSV. Outcomes are summarised per offer in the
   Review tab and feed the quarterly recalibration of weights, rules and thresholds.

Gemini's output schema has **no label field**, and evidence IDs are an **enum** of the sources
passed in. Gemini cannot set a label or cite a source it was not given. Without a key, the app
runs fully offline: the labels are identical, cards keep the analyst text, and a keyword
interpreter reads new inputs.

## Run it locally (5 minutes)

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py                                     # opens http://localhost:8501
```

Optional, to switch on Gemini: copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`
and paste your key from Google AI Studio. The app auto-picks the newest Gemini Flash model; set
`GEMINI_MODEL` to pin one.

Check it works:

```bash
python eval/run_eval.py        # grades against the 40-item answer key and 26 scenarios; writes eval/scorecard.md
pip install -r requirements-dev.txt && pytest -q   # 82 tests, offline
python eval/run_eval.py --live # adds Gemini checks, 3 trials each (needs GEMINI_API_KEY in the environment)
```

## Sample inputs for the demo

| Where | Input | Expected result |
|---|---|---|
| Test an idea | `Battery passport for VW` | Do not pursue, R4 (regulation-only trigger), R5 also fires; cites the 18 Feb 2027 deadline and Catena-X tools |
| Test an idea | `Stellantis rolled out 100+ AI use cases with Microsoft, so VW should too` | Do not pursue, R4 (peer-only); points to V1 |
| Test an idea | `Finance BPO for Mercedes, taking over German staff` | Do not pursue, R6 (job guarantee to 2034) |
| Test an idea | `Agentic warranty triage for Mercedes after-sales` | Validate first (new idea, defaults until sized) |
| What-if | W1: VW engineering supplier status confirmed | V3 moves to Pursue; VW has three Pursue ideas |
| What-if | W3: BMW B3 payback 18 months, access 4 | Scores reach Pursue now; BMW's 12-month payback rule holds it at Validate first |
| What-if | W7: Mercedes EE-PDM confirmed current | M4 moves to Pursue (right to win 3.0 to 3.5) |
| What-if | N4: one blank gap-matrix cell, no key | Run completes offline; B1 capped and flagged |
| Add a signal | "SAP opens partner model at BMW" example | D08 (SAP conversion) reopens from Do not pursue to Validate first via the R2 guard |
| Add a signal | Prompt-injection example | Flagged; no label changes |

## Repository layout

```
app.py                 Streamlit UI (9 tabs: shortlist, idea cards, test an idea, add a signal,
                       what-if, review & export, evaluation, data & sources, about)
engine/
  data.py              loads and validates data/*.csv
  signals.py           signal types, grades, decay, urgency from the decision window
  rules.py             R1-R7 do-not-pursue rules with false-positive guards
  scoring.py           attractiveness / right to win, quadrants, ceilings, proof recency
  meddpicc.py          outside-in MEDDPICC (0/1 from data; only a person sets 2)
  pipeline.py          rules -> scores -> labels -> rank -> shortlist + coverage -> overlaps
  interpret.py         THE AI STEP: Gemini (schema-constrained) + offline interpreter
  narrative.py         Gemini card drafting + evidence-tag faithfulness check
  llm.py               Gemini wrapper: model auto-pick, structured output, cache, retries
  whatif.py            scenario reruns
  review.py            review log, overrides, outreach checklist, outcomes, CRM export
  evaluate.py          scorecard against the reference answer set
data/                  research base (CSV), built by tools/build_data.py and tools/build_ideas.py
eval/                  gold_set.csv (v1.2), scenarios.yaml, run_eval.py, scorecard.md
tests/                 pytest suite (engine, AI-step guardrails with a fake Gemini, app smoke test)
```

## Add another account

Accounts are read from `data/accounts.csv`, so no code change is needed. To add one (for example
Stellantis), add rows for it to:

| File | What to add |
|---|---|
| `accounts.csv` | code, name, payback ceiling, job guarantee, calendar, sourcing rule, context, sources |
| `signals.csv` + `sources.csv` | dated signals with graded, linked sources |
| `gap_matrix.csv` | one row per theme: need, Capgemini presence, access, note |
| `proofs.csv`, `incumbents.csv`, `captives.csv` | Capgemini proof, rival suppliers, in-house units |
| `buyers.csv`, `channels.csv` | buyers by role, warm channels |
| `ideas.csv` | candidate ideas (or type them in *Test an idea*) |

Then run `python eval/run_eval.py` and `pytest -q`. The loader validates every id.

## Data and limits

- **Public information only.** Every signal holds a fact of 30 words or fewer, written in our
  own words, with a link and a date. Sources are graded A (first-party, or a vendor release that
  quotes the client), B (reputable secondary) or C (indicative).
- **Open pursuits are illustrative.** Capgemini's CRM is internal, so `data/open_pursuits.csv`
  holds five *assumed* rows to show how overlap flags work. Contract phases that only Capgemini
  can confirm (EE-PDM, ONE.CRM, supplier lists) are carried as assumptions, never as evidence.
- **A Pursue means "worth a qualification conversation".** Champion and decision criteria
  cannot be seen from outside; the MEDDPICC panel turns them into discovery questions.
- **Gemini free tier:** Google may use inputs to improve its products. Use public data only.
  Switch on billing (paid tier) before any use with client data or by users in the EEA.
- **Outreach:** next steps use warm channels only (existing contact, partner co-sell, briefing,
  tender, letter), because §7 UWG requires prior consent for B2B marketing email in Germany.
  The tool sends nothing.

Facts were checked on 5 December 2026. The research behind every row is in research steps 1 to 17.
