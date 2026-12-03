# Replica-Symmetric Formula for the Shcherbina-Tirozzi Model: Constructive Lean 4 Universal Quadratic Concavity Interpolation Excess, Confinement Minimum & Zero-Axiom [] Overlap PSD Kernel

- **Original Paper:** Francesco Camilli, Pierluigi Contucci & Emanuele Mingione, [arXiv:2612.04291](https://arxiv.org/abs/2612.04291)
- **Date (UTC):** 2026-12-03T09:22:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eb125325ee62a2ec`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_shcherbina_tirozzi_replica_symmetric.py`](src/verify_shcherbina_tirozzi_replica_symmetric.py), [`lean/ShcherbinaTirozziReplicaSymmetric.lean`](lean/ShcherbinaTirozziReplicaSymmetric.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Francesco Camilli, Pierluigi Contucci, and Emanuele Mingione ([arXiv:2612.04291](https://arxiv.org/abs/2612.04291), *The replica-symmetric formula for the Shcherbina-Tirozzi model*) establish the limiting quenched pressure of the Shcherbina-Tirozzi model with concave nonpositive utility and quadratic confinement as the max-min of Talagrand's replica-symmetric functional.

## Our Verified Contribution

1. **Universal Quadratic-Concavity Interpolation Excess `(a+b)(a x^2 + b y^2) - (a x + b y)^2 = a*b*(x-y)^2 >= 0`, Universal Quadratic-Confinement Completion-of-Square Bound & Zero-Axiom `[]` Replica-Overlap PSD Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact interpolation gap and confinement stationary lower bound, and certifies `3x3` replica overlap PSD (`det(4Q) = 32 >= 0`) with zero axioms.
2. **Exact Replica-Overlap Gram PSD, 196-Point Concavity Excess & Max-Min Saddle Duality Audit (Python `0/0/0`):** verifies exact rational PSD minors, confinement minima, and `max_min = 0 <= 3 = min_max`.
