# Sweep #20623 — Label symmetry, canonical parametrization and the homoscedastic restriction in two-component Gaussian mixtures (`arXiv:2612.11344`, Cycle #2171)

- **Date:** 2026-12-08
- **Paper:** *Label symmetry, canonical parametrization and the homoscedastic restriction in two-component Gaussian mixtures*, `arXiv:2612.11344` (`Statistical Mixture Identifiability & Symmetry (stat.ME)`)
- **Contribution:** [#18837 — `contributions/2026-12-08_gaussian_mixture_label_symmetry/NOTE.md`](../contributions/2026-12-08_gaussian_mixture_label_symmetry/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20653` | **Verifier SHA-256:** `8b4756d8845f94809e3d2fc4454dd16d2ed63f76a3869f031618d27461a593b0`
- **Verification:** **CLEAN PASS** — `python -W error verify_gaussian_mixture_label_symmetry.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GaussianMixtureLabelSymmetry.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q two-component homoscedastic mixture moment pairs under label switching and variance excess lower bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including mixMeanS_swap, mixVarExcess_swap, and mixVarExcess_nonneg (ALL_ZERO_BAD)
