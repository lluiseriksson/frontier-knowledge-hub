# Sweep #28287 — Variational Estimates for the Uncentered Hardy-Littlewood Maximal Operator on Finite Graphs (`arXiv:2612.08898`, Cycle #3161)

- **Date:** 2026-12-10
- **Paper:** *Variational Estimates for the Uncentered Hardy-Littlewood Maximal Operator on Finite Graphs*, `arXiv:2612.08898` (`Classical Analysis and ODEs (math.CA)`)
- **Contribution:** [#25416 — `contributions/2026-12-10_hl_maximal_graph_variation/NOTE.md`](../contributions/2026-12-10_hl_maximal_graph_variation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28192` | **Verifier SHA-256:** `6e6aeb2800951fd6511b14b68e83ffe3722a1f4fa3b5373e6a47b64041d51608`
- **Verification:** **CLEAN PASS** — `python -W error verify_hl_maximal_graph_variation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HlMaximalGraphVariation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q graph-variation suites confirming Var_p(M 1_0)/Var_p(1_0) = (n-1)/n on K_n, K_4 - e edge-jump witness, and sharp interpolation equ 5-1
- Formalized 20 Init-only Lean 4.36.0 theorems including kn_hl_constant_monotone, equ32_eta_cleared, and indicator_spike_var1 (ALL_ZERO_BAD)
