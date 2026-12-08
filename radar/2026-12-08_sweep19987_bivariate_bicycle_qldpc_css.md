# Sweep #19987 — Ultra-high-rate qLDPC codes with static qubits (`arXiv:2612.11514`, Cycle #1980)

- **Date:** 2026-12-08
- **Paper:** *Ultra-high-rate qLDPC codes with static qubits*, `arXiv:2612.11514` (`Quantum Error Correction & qLDPC Codes (quant-ph)`)
- **Contribution:** [#18491 — `contributions/2026-12-08_bivariate_bicycle_qldpc_css/NOTE.md`](../contributions/2026-12-08_bivariate_bicycle_qldpc_css/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20017` | **Verifier SHA-256:** `a181226595425772161387120c4f8325a271f9145411f9611485fdfb02ad01ae`
- **Verification:** **CLEAN PASS** — `python -W error verify_bivariate_bicycle_qldpc_css.py` -> `CHECKS=12`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BivariateBicycleQldpcCss.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 12 exact-Q/F2 bivariate-bicycle polynomial-ring CSS commutativity, rank-nullity, and CZ-count checks
- Formalized 20 Init-only Lean 4.36.0 theorems including stabilizer_parity_even_sum, rate_complement_bound, and css_rank_equal_double (ALL_ZERO_BAD)
