# Failure of Bootstrapping the Zeroth Betti Curve: Constructive Lean 4 Universal Inductive Bootstrap Distinct-Fraction Strict Deficit (0 < (n-1)^n < n^n for all n >= 2), Variance-Deficit Inconsistency & Zero-Axiom [] Kernel

- **Original Paper:** Wen Su, [arXiv:2612.02066](https://arxiv.org/abs/2612.02066)
- **Date (UTC):** 2026-12-03T15:43:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8423e953c774853b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_betti0_bootstrap_fail.py`](src/verify_betti0_bootstrap_fail.py), [`lean/Betti0BootstrapFail.lean`](lean/Betti0BootstrapFail.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wen Su ([arXiv:2612.02066](https://arxiv.org/abs/2612.02066), *On the failure of bootstrapping the zeroth Betti curve*) proves ordinary n-out-of-n bootstrap fails even after rescaling due to distinct-count fluctuations and resample-overlap variance deficit, while m-out-of-n subsampling (m/n -> 0) restores consistency.

## Our Verified Contribution

1. **Universal Inductive Bootstrap Distinct-Fraction Strict Deficit (`n >= 2 -> 0 < (n-1)^n < n^n`, certifying strictly positive omission rate `((n-1)/n)^n > 0` and distinct fraction `< 1`), Strict Variance-Deficit Inconsistency & Zero-Axiom `[]` `n = 4 -> 175/256` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves the finite-sample bootstrap overlap mechanism.
2. **Exact-Q `n = 2, 3, 4` Appearance Probability (`3/4, 19/27, 175/256`) & Subsampling-Decay Audit (Python `0/0/0`):** checks exact rational bootstrap fractions.
