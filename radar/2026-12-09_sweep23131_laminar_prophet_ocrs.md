# Sweep #23131 — Optimal Non-Adaptive Prophet Inequalities for Laminar Matroids (`arXiv:2612.10729`, Cycle #2455)

- **Date:** 2026-12-09
- **Paper:** *Optimal Non-Adaptive Prophet Inequalities for Laminar Matroids*, `arXiv:2612.10729` (`Online Contention Resolution & Laminar Prophet Inequalities (cs.DS, cs.GT)`)
- **Contribution:** [#20960 — `contributions/2026-12-09_laminar_prophet_ocrs/NOTE.md`](../contributions/2026-12-09_laminar_prophet_ocrs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22657` | **Verifier SHA-256:** `1c18fdd8792680dc3b6f3e2c1a8c6a844808920074504cc19dd9a9e572a84b33`
- **Verification:** **CLEAN PASS** — `python -W error verify_laminar_prophet_ocrs.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LaminarProphetOcrs.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q ex-ante relaxation, OCRS alpha >= 1/2.317 selection aggregation, and capped-OCRS headroom g_h/r < 1 - 2*alpha checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ocrs_agg_two, capped_headroom_add_pos, and prophet_two_stage_chain (ALL_ZERO_BAD)
