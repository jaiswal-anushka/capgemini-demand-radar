# Reference answer set

- `gold_set.csv`: 40 gold items. 19 scored ideas (research step 12, with step 17 corrections) and 21 do-not-pursue items (step 13).
- `scenarios.yaml`: 26 scenario tests: what-ifs W1-W7, traps T1-T6, guards G1-G6, coverage C1-C2, robustness N1-N5.
- `run_eval.py`: grades a run and writes `scorecard.md`. Add `--live` for the Gemini checks (three trials each, pass^3).

## Version history
- **v1.0** (step 14): 40 items, 25 scenarios.
- **v1.1** (step 17): M4 rescored after the PLM.AI trigger (U 3→4, V 2.5→3) and the new proof-recency rule (R 4→3); M5 R 3.5→3. Added W7 (EE-PDM confirmed → M4 Pursue).
- **v1.2** (prototype build, 5 Dec 2026):
  - D06 (VW BPO with staff transfer) now also accepts R3. VW Group Services (13,500+) is a captive for shared services, so R3 applies. Because the rules run in order, R3 is reported first. The gold label is unchanged.
  - W6: under a 3.75 bar, V5 also drops to Park, so V2 reaches VW's shortlist on rank rather than as a coverage pick. The property tested is unchanged: VW keeps an expansion idea.
  - The coverage rule is strict. An "expansion → whitespace" idea counts as expansion only, so Mercedes' whitespace slot is filled by M2 as a coverage pick.

The gold changes only with a written reason, and every change triggers a full rerun.
