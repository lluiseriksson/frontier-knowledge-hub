# Sweep #29844 — Quantitative stability of nonlocal Polya-Szego inequality, Faber-Krahn inequality and Gidas-Ni-Nirenberg symmetry under domain perturbation (`arXiv:2612.15462`, Cycle #3383)

- **Date:** 2026-12-10
- **Paper:** *Quantitative stability of nonlocal Polya-Szego inequality, Faber-Krahn inequality and Gidas-Ni-Nirenberg symmetry under domain perturbation*, `arXiv:2612.15462` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#26753 — `contributions/2026-12-10_nonlocal_polya_szego_stability/NOTE.md`](../contributions/2026-12-10_nonlocal_polya_szego_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29749` | **Verifier SHA-256:** `5658ba873be1fa46790aa2c1ebfd8965006b38cebecf1f34b52aa09abcb9c1b7`
- **Verification:** **CLEAN PASS** — `python -W error verify_nonlocal_polya_szego_stability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonlocalPolyaSzegoStability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q nonlocal PDE suites confirming discrete Gagliardo seminorm rearrangement drop, stability exponent positivity, and Faber-Krahn monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including polya_szego_deficit_nonneg, stability_exponent_positive, and faber_krahn_eigenvalue_drop (ALL_ZERO_BAD)
