# Sweep #20554 — Imitation Imports a Teacher's Mistakes; Selection Entrenches the Student's Own (`arXiv:2612.11691`, Cycle #2102)

- **Date:** 2026-12-08
- **Paper:** *Imitation Imports a Teacher's Mistakes; Selection Entrenches the Student's Own*, `arXiv:2612.11691` (`Policy Gradient Weight Ordering & Selection Dynamics (cs.LG, cs.AI, cs.CL)`)
- **Contribution:** [#18768 — `contributions/2026-12-08_imitation_selection_entrenchment_weights/NOTE.md`](../contributions/2026-12-08_imitation_selection_entrenchment_weights/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20584` | **Verifier SHA-256:** `58791fff62b2e214671898b0801a192acf9337e1864283db9960c98e077b63da`
- **Verification:** **CLEAN PASS** — `python -W error verify_imitation_selection_entrenchment_weights.py` -> `CHECKS=17`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ImitationSelectionEntrenchmentWeights.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 17 exact-Q gradient sensitivity evaluations across p in (0, 1) and k in {2, 3, 4} confirming RL <= rejection <= imitation ordering
- Formalized 20 Init-only Lean 4.36.0 theorems including centeredAdvSum_zero, wRej2_factor_poly, and rl2_le_rej2 (ALL_ZERO_BAD)
