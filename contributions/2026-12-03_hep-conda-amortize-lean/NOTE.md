# HEP Packaging Coordination: Distributing the HEP software ecosystem on conda-forge: Constructive Lean 4 Universal build-amortization dominance proving single-build + binary fetch (`tBuild + u * tFetch`) beats per-user source compilation (`u * tBuild`) whenever `u * tFetch < (u - 1) * tBuild`

- **Original Paper:** Matthew Feickert, Christopher Burr, Lindsey Gray, Giordon Stark, [arXiv:2612.04268](https://arxiv.org/abs/2612.04268)
- **Date (UTC):** 2026-12-04T02:34:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3f3cd9fac4e1c5d4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hep_conda_amortize.py`](src/verify_hep_conda_amortize.py), [`lean/HepCondaAmortize.lean`](lean/HepCondaAmortize.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matthew Feickert, Christopher Burr, Lindsey Gray, Giordon Stark ([arXiv:2612.04268](https://arxiv.org/abs/2612.04268), *HEP Packaging Coordination: Distributing the HEP software ecosystem on conda-forge*) study HEP Packaging Coordination: Distributing the HEP software ecosystem on conda-forge.

## Our Verified Contribution

1. **Universal build-amortization dominance proving single-build + binary fetch (`tBuild + u * tFetch`) beats per-user source compilation (`u * tBuild`) whenever `u * tFetch < (u - 1) * tBuild` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HEP Conda-Forge Binary Distribution Build-Time Amortization Bound) (Python `0/0/0`, `3f3cd9fac4e1c5d4`):** exact-Q/integer verification.
