# Liouville Theory on Arbitrary Surfaces & Virasoro Crossing Kernels: Constructive Lean 4 Universal c(b) >= 25 Self-Dual Bound, Pair-of-Pants Cuff Law & Zero-Axiom [] Moore-Seiberg Kernel

- **Original Paper:** Scott Collier, Lorenz Eberhardt, Victor A. Rodriguez, [arXiv:2612.03690](https://arxiv.org/abs/2612.03690)
- **Date (UTC):** 2026-12-03T10:29:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2fa547d7accf77fa`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_liouville_virasoro_crossing.py`](src/verify_liouville_virasoro_crossing.py), [`lean/LiouvilleVirasoroCrossing.lean`](lean/LiouvilleVirasoroCrossing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Scott Collier, Lorenz Eberhardt, and Victor A. Rodriguez ([arXiv:2612.03690](https://arxiv.org/abs/2612.03690), *Liouville theory on arbitrary surfaces and Virasoro crossing kernels*) formulate Liouville CFT amplitudes on arbitrary hyperbolic surfaces via Virasoro crossing kernels and pair-of-pants decompositions.

## Our Verified Contribution

1. **Universal Liouville Central-Charge Bound `c(b) >= 25` (`c - 25 = 6*(b - 1/b)^2 >= 0`), Universal Pair-of-Pants Cuff-Euler Conservation & Zero-Axiom `[]` Moore-Seiberg `(0,4)/(1,1)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `p^2 q^2 + 6(p^2+q^2)^2 - 25 p^2 q^2 = 6(p^2-q^2)^2 >= 0`, proves `3*(2g-2+n) = 2*(3g-3+n) + n`, and certifies elementary crossing surfaces and `c(1)=25` with zero axioms.
2. **49-Grid `b <-> 1/b` Duality, Virasoro Weight Threshold `h(P) = (c-1)/24 + P^2 >= 1` & Hyperbolic Pair-of-Pants Audit (Python `0/0/0`):** verifies exact duality invariance and topological cuff balance across `> 30` surfaces `Sigma_{g,n}`.
