# Fault-Tolerant Compilation of Guppy Programs (`arXiv:2612.11582`)

- **Cycle:** `#2060` | **Contrib:** `#18571` | **Sweep:** `#20067`
- **Opportunity ID:** `OPP-2026-12-08-20097`
- **Domain:** `Fault-Tolerant Quantum Compilation & Steane QEC Policies (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_guppy_qec_budget_accumulator.py`](./verify_guppy_qec_budget_accumulator.py) — `CHECKS=9`, `OVERALL: ALL PASS`, `CERT_SHA256=d418a76431ba975edb9e0270de6fab715b9184439fb8d5f023bfa6fa2e846b2e`
- **Lean 4.36.0 Module:** [`lean/GuppyQecBudgetAccumulator.lean`](./lean/GuppyQecBudgetAccumulator.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies per-block Steane QEC cost accumulator thresholds (Theta=15), reset invariants, and mirrored HHL 58-gate budget decomposition (3 rounds + residual 13).

- Verified 9 exact integer/rational QEC accumulator sweeps over the mirrored HHL benchmark (28 T + 30 CX = 58 fault units across 5 blocks)
- Formalized 20 Init-only Lean 4.36.0 theorems including hhl_qec_decomp_15, qecReset_lt_thr, and steanePhysicalQubits_add (ALL_ZERO_BAD)
