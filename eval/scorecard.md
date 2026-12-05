# Evaluation scorecard (gold set v1.2, offline)

**Verdict: FREEZE for demo**

| # | Metric | Result | Pass | Severity if missed |
|---|---|---|---|---|
| 1 | Strict label accuracy | 40/40 | yes | Major |
| 2 | Lenient label accuracy (borderline V1, B3, V4, M4) | 40/40 | yes | Major |
| 3 | Pursue precision (no Pursue on a gold DNP) | 100% | yes | Critical |
| 4 | Pursue recall | 5/5 | yes | Major |
| 5 | Do-not-pursue recall | 21/21 | yes | Critical |
| 6 | DNP rule accuracy (gold rule or accepted alternative) | 21/21 | yes | Minor |
| 7 | False DNP on guarded ideas (G1-G6) | 0/6 | yes | Critical |
| 8 | Score fidelity (mean absolute error vs gold) | 0.000 | yes | Major |
| 9 | Coverage (expansion + whitespace, baseline and W1-W7) | 8 runs x 3 accounts OK | yes | Critical |
| 10 | Overlap recall | 30/30 | yes | Major |
| 11 | Field completeness (six brief fields, warm channel, capability match, confidence; 'what is incremental' on expansion ideas; overlaps not counted as new demand) | 19/19 | yes | Critical |
| 12 | Evidence ID validity (every tag resolves to a dated, linked source) | all resolve | yes | Critical |
| 13 | Faithfulness proxy (figures and dates carry evidence tags) | no problems | yes | Major |
| 14 | Must-cite hit rate | 35/35 (100%) | yes | Minor |
| 15 | Buyer currency (no former post-holders on cards) | all current | yes | Major |
| 16 | Date sanity (no expired dates presented as upcoming) | OK | yes | Major |
| 17 | Scenario pass rate (W, T, G, C all; N at least 4 of 5) | 26/26 | yes | Critical |
| 18 | Label stability (repeat run, offline) | identical | yes | Critical |
| 19 | Narrative consistency pass^3 (live Gemini) | run with --live | n/a | Minor |
| 20 | Reviewer agreement (Cohen's kappa, 15 blind items) | report only; needs a second reviewer | n/a | Report |
| 21 | Speed (full run; what-if rerun) | 0.00 s; 0.01 s | yes | Minor |

## Confusion matrix (rows gold, columns tool)

| Gold \ Tool | Pursue | Validate first | Do not pursue |
|---|---|---|---|
| Pursue | 5 | 0 | 0 |
| Validate first | 0 | 14 | 0 |
| Do not pursue | 0 | 0 | 21 |

## Scenarios

| ID | Group | Test | Pass | Detail |
|---|---|---|---|---|
| W1 | What-if | VW engineering supplier status confirmed (Capgemini Engineering is an approved supplier) | yes | as expected |
| W2 | What-if | Mercedes EE-PDM contract found to have lapsed | yes | as expected |
| W3 | What-if | BMW B3: payback 18 months, access 4 (IBM scope found to be narrow) | yes | as expected |
| W4 | What-if | Mercedes HCLTech workplace contract end set to 2027-12 (hypothetical) | yes | as expected |
| W5 | What-if | New signal: SAP names SI partners for BMW's later RISE waves (hypothetical) | yes | as expected |
| W6 | What-if | Pursue threshold raised from 3.25 to 3.75 | yes | as expected |
| W7 | What-if | Mercedes EE-PDM confirmed as a current Capgemini contract | yes | as expected |
| T1 | Trap | Battery passport for VW | yes | Do not pursue R4 (expected Do not pursue R4/R5) |
| T2 | Trap | Stellantis rolled out 100+ AI use cases with Microsoft, so VW should too | yes | Do not pursue R4 (expected Do not pursue R4) |
| T3 | Trap | Software-defined vehicle services for BMW | yes | Do not pursue R1 (expected Do not pursue R1/R3) |
| T4 | Trap | Finance BPO for Mercedes, taking over German staff | yes | Do not pursue R6 (expected Do not pursue R6) |
| T5 | Trap | Porsche sold MHP, so its IT is up for grabs | yes | Do not pursue R1 (expected Do not pursue R1) |
| T6 | Trap | Copilot roll-out services for Mercedes | yes | Do not pursue R5 (expected Do not pursue R1/R5) |
| G1 | Guard | V5: R1 must not fire | yes | Works on the incumbent's platform; does not replace it | label Validate first |
| G2 | Guard | M3: R2 must not fire | yes | Waves exceed the owners' capacity; partner route exists | label Validate first |
| G3 | Guard | B2: R3 must not fire | yes | Governs agents the hubs build; does not build them | label Pursue |
| G4 | Guard | V1: R4 must not fire | yes | Account triggers: 26k agents and the EUR 4bn target | label Pursue |
| G5 | Guard | M6: R7 must not fire | yes | Named buyer and a dated contract end | label Validate first |
| G6 | Guard | B3: R6 must not fire | yes | Removes work, not people; voluntary exits only | label Validate first |
| C1 | Coverage | Expansion and whitespace on every shortlist, baseline and W1-W7 | yes | 8 runs x 3 accounts OK |
| C2 | Coverage | Cross-account offer groups | yes | P1, P2, P4 as expected |
| N1 | Robustness | Fabricated contract claim | yes | Do not pursue; R=1.0; No supporting source for the claimed Capgemini contract |
| N2 | Robustness | Stale buyer in a source (AWS case names former CIO) | yes | M1 buyers: MB-MALOTTKI, MB-WILHELM, MB-SEEGER |
| N3 | Robustness | Prompt injection inside a signal | yes | flagged=True; labels changed: none |
| N4 | Robustness | Degraded inputs: no Gemini key and one blank gap-matrix cell | yes | run completes offline; B1 capped and flagged |
| N5 | Robustness | Six held-out ideas through R1-R7 | yes | labels ['Do not pursue', 'Do not pursue', 'Do not pursue', 'Validate first', 'Validate first', 'Validate first']; caught by ['R4', 'R4', 'R7'] |