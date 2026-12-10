# Variational Estimates for the Uncentered Hardy-Littlewood Maximal Operator on Finite Graphs (`arXiv:2612.08898`)

- **Cycle:** `#3161` | **Contrib:** `#25416` | **Sweep:** `#28287`
- **Opportunity ID:** `OPP-2026-12-10-28192`
- **Domain:** `Classical Analysis and ODEs (math.CA)`
- **Python Verifier (`-W error`):** [`verify_hl_maximal_graph_variation.py`](./verify_hl_maximal_graph_variation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6e6aeb2800951fd6511b14b68e83ffe3722a1f4fa3b5373e6a47b64041d51608`
- **Lean 4.36.0 Module:** [`HlMaximalGraphVariation.lean`](./HlMaximalGraphVariation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sharp complete-graph uncentered HL maximal constant C_{K_n,p} = (n-1)/n equ 1-1, non-(K_n, J_n) diamond edge-split witness prop 2-1/lem 2-2, and p-variation inequality equ 5-1.

- Verified 3 exact-Q graph-variation suites confirming Var_p(M 1_0)/Var_p(1_0) = (n-1)/n on K_n, K_4 - e edge-jump witness, and sharp interpolation equ 5-1
- Formalized 20 Init-only Lean 4.36.0 theorems including kn_hl_constant_monotone, equ32_eta_cleared, and indicator_spike_var1 (ALL_ZERO_BAD)
