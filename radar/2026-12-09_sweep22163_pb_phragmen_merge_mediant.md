# Sweep #22163 — Strategic Merging of Project Proposals in Participatory Budgeting (`arXiv:2612.10872`, Cycle #2376)

- **Date:** 2026-12-09
- **Paper:** *Strategic Merging of Project Proposals in Participatory Budgeting*, `arXiv:2612.10872` (`Participatory Budgeting Strategic Merging, Phragmen & MES (cs.GT)`)
- **Contribution:** [#20112 — `contributions/2026-12-09_pb_phragmen_merge_mediant/NOTE.md`](../contributions/2026-12-09_pb_phragmen_merge_mediant/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22193` | **Verifier SHA-256:** `6b5ad9dda08bcf4fc8971ee1abf60fc1310fcdb9f6db9d02df2a90ffbe6efebd`
- **Verification:** **CLEAN PASS** — `python -W error verify_pb_phragmen_merge_mediant.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PbPhragmenMergeMediant.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Phragmen mediant merging, Method of Equal Shares endowment cap, and budget shortfall impossibility checks
- Formalized 20 Init-only Lean 4.36.0 theorems including phragmen_merge_left, mediant_enclosure, and capShare_idempotent (ALL_ZERO_BAD)
