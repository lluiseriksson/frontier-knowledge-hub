# Ultra-high-rate qLDPC codes with static qubits (`arXiv:2612.11514`)

- **Cycle:** `#1980` | **Contrib:** `#18491` | **Sweep:** `#19987`
- **Opportunity ID:** `OPP-2026-12-08-20017`
- **Domain:** `Quantum Error Correction & qLDPC Codes (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_bivariate_bicycle_qldpc_css.py`](./verify_bivariate_bicycle_qldpc_css.py) — `CHECKS=12`, `OVERALL: ALL PASS`, `CERT_SHA256=a181226595425772161387120c4f8325a271f9145411f9611485fdfb02ad01ae`
- **Lean 4.36.0 Module:** [`lean/BivariateBicycleQldpcCss.lean`](./lean/BivariateBicycleQldpcCss.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Certifies bivariate-bicycle CSS parity orthogonality AB + BA = 0 (mod 2), F2 logical dimension k = n - rank(HX) - rank(HZ), and CZ gate counts 2Jmw.

- Verified 12 exact-Q/F2 bivariate-bicycle polynomial-ring CSS commutativity, rank-nullity, and CZ-count checks
- Formalized 20 Init-only Lean 4.36.0 theorems including stabilizer_parity_even_sum, rate_complement_bound, and css_rank_equal_double (ALL_ZERO_BAD)
