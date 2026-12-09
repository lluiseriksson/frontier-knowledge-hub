# Optimal Non-Adaptive Prophet Inequalities for Laminar Matroids (`arXiv:2612.10729`)

- **Cycle:** `#2455` | **Contrib:** `#20960` | **Sweep:** `#23131`
- **Opportunity ID:** `OPP-2026-12-09-22657`
- **Domain:** `Online Contention Resolution & Laminar Prophet Inequalities (cs.DS, cs.GT)`
- **Python Verifier (`-W error`):** [`verify_laminar_prophet_ocrs.py`](./verify_laminar_prophet_ocrs.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1c18fdd8792680dc3b6f3e2c1a8c6a844808920074504cc19dd9a9e572a84b33`
- **Lean 4.36.0 Module:** [`lean/LaminarProphetOcrs.lean`](./lean/LaminarProphetOcrs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ex-ante prophet relaxation E[OPT] <= sum nu_i(x_i), OCRS alpha-selectability aggregation, and capped headroom slack bounds.

- Verified 3 exact-Q ex-ante relaxation, OCRS alpha >= 1/2.317 selection aggregation, and capped-OCRS headroom g_h/r < 1 - 2*alpha checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ocrs_agg_two, capped_headroom_add_pos, and prophet_two_stage_chain (ALL_ZERO_BAD)
