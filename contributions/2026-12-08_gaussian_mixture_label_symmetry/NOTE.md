# Label symmetry, canonical parametrization and the homoscedastic restriction in two-component Gaussian mixtures (`arXiv:2612.11344`)

- **Cycle:** `#2171` | **Contrib:** `#18837` | **Sweep:** `#20623`
- **Opportunity ID:** `OPP-2026-12-08-20653`
- **Domain:** `Statistical Mixture Identifiability & Symmetry (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_gaussian_mixture_label_symmetry.py`](./verify_gaussian_mixture_label_symmetry.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8b4756d8845f94809e3d2fc4454dd16d2ed63f76a3869f031618d27461a593b0`
- **Lean 4.36.0 Module:** [`lean/GaussianMixtureLabelSymmetry.lean`](./lean/GaussianMixtureLabelSymmetry.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies two-component mixture mean and variance excess invariance under label-switching involution tau(p, mu1, mu2) = (1 - p, mu2, mu1).

- Verified 3 exact-Q two-component homoscedastic mixture moment pairs under label switching and variance excess lower bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including mixMeanS_swap, mixVarExcess_swap, and mixVarExcess_nonneg (ALL_ZERO_BAD)
