# Macroscopic QED for cavity-modified condensed matter: When does the static picture fail? (`arXiv:2612.10077`)

- **Cycle:** `#2706` | **Contrib:** `#22311` | **Sweep:** `#24717`
- **Opportunity ID:** `OPP-2026-12-09-24622`
- **Domain:** `Condensed Matter & Quantum Physics, Macroscopic Cavity QED (cond-mat.mes-hall, quant-ph)`
- **Python Verifier (`-W error`):** [`verify_macroscopic_qed.py`](./verify_macroscopic_qed.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=32538bd67a7c159e3a0650e54a8b070ec92f080a45ef9e023ee8f7aca96e1192`
- **Lean 4.36.0 Module:** [`lean/MacroscopicQEDStaticLimit.lean`](./lean/MacroscopicQEDStaticLimit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies macroscopic QED Hamiltonian splitting, diamagnetic quadratic completion stability, and dynamic vs static energy denominator gap.

- Verified 3 exact-Q Hamiltonian partition, 80 diamagnetic completion forms c*A^2 + 2*b*A + d > 0, and 12 cavity-retardation gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including quadratic_completion_identity, quadratic_stability_nonneg, and static_vs_full_difference (ALL_ZERO_BAD)
