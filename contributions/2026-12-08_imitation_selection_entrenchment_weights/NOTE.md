# Imitation Imports a Teacher's Mistakes; Selection Entrenches the Student's Own (`arXiv:2612.11691`)

- **Cycle:** `#2102` | **Contrib:** `#18768` | **Sweep:** `#20554`
- **Opportunity ID:** `OPP-2026-12-08-20584`
- **Domain:** `Policy Gradient Weight Ordering & Selection Dynamics (cs.LG, cs.AI, cs.CL)`
- **Python Verifier (`-W error`):** [`verify_imitation_selection_entrenchment_weights.py`](./verify_imitation_selection_entrenchment_weights.py) — `CHECKS=17`, `OVERALL: ALL PASS`, `CERT_SHA256=58791fff62b2e214671898b0801a192acf9337e1864283db9960c98e077b63da`
- **Lean 4.36.0 Module:** [`lean/ImitationSelectionEntrenchmentWeights.lean`](./lean/ImitationSelectionEntrenchmentWeights.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies strict per-update gradient weight hierarchy w_RL(p, k) <= w_rej(p, k) <= w_imit(p) and exact centered advantage cancellation.

- Verified 17 exact-Q gradient sensitivity evaluations across p in (0, 1) and k in {2, 3, 4} confirming RL <= rejection <= imitation ordering
- Formalized 20 Init-only Lean 4.36.0 theorems including centeredAdvSum_zero, wRej2_factor_poly, and rl2_le_rej2 (ALL_ZERO_BAD)
