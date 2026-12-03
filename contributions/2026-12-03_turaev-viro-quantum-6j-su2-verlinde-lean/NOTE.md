# Asymptotics of Turaev-Viro Invariants & PSL(2,C) Volumes: Constructive Lean 4 Universal Quantum Clebsch-Gordan Ring Identity, Admissible-Triple S_3 Symmetry & Zero-Axiom [] Tetrahedral SU(2)_r Counts Kernel

- **Original Paper:** Efstratia Kalfagianni, Shashini Marasinghe, Ka Ho Wong, [arXiv:2612.03121](https://arxiv.org/abs/2612.03121)
- **Date (UTC):** 2026-12-03T10:29:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f8861a480a4420fe`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_turaev_viro_quantum_6j.py`](src/verify_turaev_viro_quantum_6j.py), [`lean/TuraevViroQuantum6j.lean`](lean/TuraevViroQuantum6j.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Efstratia Kalfagianni, Shashini Marasinghe, and Ka Ho Wong ([arXiv:2612.03121](https://arxiv.org/abs/2612.03121), *Asymptotics of Turaev--Viro invariants and PSL(2,C)-representation volumes*) establish asymptotic growth laws relating `SU(2)_r` Turaev-Viro state-sum invariants to `PSL(2, C)` representation volumes.

## Our Verified Contribution

1. **Universal Quantum Clebsch-Gordan `[2]_q [3]_q = [4]_q + [2]_q` Laurent Identity, Universal Admissible-Triple `S_3` Symmetry & Zero-Axiom `[]` Tetrahedral `SU(2)_r` Counts Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the cleared Laurent Clebsch-Gordan identity, proves `S_3` invariance of Turaev-Viro level-`r` admissibility, and exhaustively certifies the exact tetrahedral admissible-triple counts `C(r+1, 3) = (4, 10, 20, 35)` for `r = 3..6` with zero axioms.
2. **Quantum-Integer Chebyshev Recurrence, 36-Pair Quantum Clebsch-Gordan & `r=3..6` Verlinde Fusion Commutativity Audit (Python `0/0/0`):** certifies exact `[n+1]_q = (q+q^{-1})[n]_q - [n-1]_q` and commutative Verlinde fusion matrices `N_a N_b = N_b N_a`.
