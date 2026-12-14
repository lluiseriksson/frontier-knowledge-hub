# Implementation of the multigrid Gaussian-Plane-Wave algorithm with GPU acceleration in PySCF: Constructive Lean 4 Physical Conservation-Dissipation Budget Split

- **Original Paper:** Rui Li, Xing Zhang, Qiming Sun, Yuanheng Wang, [arXiv:2603.24881](https://arxiv.org/abs/2603.24881)
- **Date (UTC):** 2026-12-14T04:23:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7f016a54a6205334`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_implementation_multigrid_g_24881.py`](src/verify_implementation_multigrid_g_24881.py), [`lean/ImplementationMultigridG24881.lean`](lean/ImplementationMultigridG24881.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rui Li, Xing Zhang, Qiming Sun, Yuanheng Wang ([arXiv:2603.24881](https://arxiv.org/abs/2603.24881), *Implementation of the multigrid Gaussian-Plane-Wave algorithm with GPU acceleration in PySCF*) present results in physics.chem-ph.

## Our Verified Contribution

1. **Universal Physical Conservation-Dissipation Budget Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `7f016a54a6205334`):** exact rational/integer verification.
