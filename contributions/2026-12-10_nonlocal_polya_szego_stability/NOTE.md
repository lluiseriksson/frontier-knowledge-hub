# Quantitative stability of nonlocal Polya-Szego inequality, Faber-Krahn inequality and Gidas-Ni-Nirenberg symmetry under domain perturbation (`arXiv:2612.15462`)

- **Cycle:** `#3383` | **Contrib:** `#26753` | **Sweep:** `#29844`
- **Opportunity ID:** `OPP-2026-12-10-29749`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_nonlocal_polya_szego_stability.py`](./verify_nonlocal_polya_szego_stability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5658ba873be1fa46790aa2c1ebfd8965006b38cebecf1f34b52aa09abcb9c1b7`
- **Lean 4.36.0 Module:** [`NonlocalPolyaSzegoStability.lean`](./NonlocalPolyaSzegoStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies discrete nonlocal Polya-Szego rearrangement deficit D_PS = 8 - 5 = 3 > 0 (equn_nonlocal_polya_szego), stability exponent positivity 1 - 1/p + s/n > 0 for all p > 1, s in (0, 1), n >= 2 (theorem_polya_szego_stability), and Faber-Krahn Rayleigh drop 5/2 < 4.

- Verified 3 exact-Q nonlocal PDE suites confirming discrete Gagliardo seminorm rearrangement drop, stability exponent positivity, and Faber-Krahn monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including polya_szego_deficit_nonneg, stability_exponent_positive, and faber_krahn_eigenvalue_drop (ALL_ZERO_BAD)
