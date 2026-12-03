# Monodromy Defects, 't Hooft Anomalies & SSB: Constructive Lean 4 Universal Kramers T^2=-I Degeneracy Obstruction, Fidkowski-Kitaev Z_8 Stacking & Zero-Axiom [] 64-Triple H^2(Z_2 x Z_2) Cocycle Kernel

- **Original Paper:** Philip Boyle Smith, Marco Caramanti, Gabriel Cuomo, Michele Tortora & Yifan Wang, [arXiv:2612.04305](https://arxiv.org/abs/2612.04305)
- **Date (UTC):** 2026-12-03T09:22:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6c794eabb294e7f5`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_monodromy_defect_anomalies.py`](src/verify_monodromy_defect_anomalies.py), [`lean/MonodromyDefectAnomalies.lean`](lean/MonodromyDefectAnomalies.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Philip Boyle Smith, Marco Caramanti, Gabriel Cuomo, Michele Tortora, and Yifan Wang ([arXiv:2612.04305](https://arxiv.org/abs/2612.04305), *Monodromy defects, anomalies, and spontaneous symmetry breaking*) show how global 't Hooft anomalies on monodromy defects (including 3d Majorana fermion-parity twist defects) constrain symmetry realization and force spontaneous symmetry breaking or degeneracy.

## Our Verified Contribution

1. **Universal Kramers `T^2 = -I` No-1D-Subspace Obstruction, Universal Fidkowski-Kitaev `Z_8` Anomaly Stacking & Zero-Axiom `[]` 64-Triple `H^2(Z_2 x Z_2, U(1))` 2-Cocycle Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively for every nonzero `(a, b) in Z^2` that `<v, Tv> = 0` and `det([v, Tv]) = a^2 + b^2 > 0` (forbidding any unique 1D `T`-invariant ground state), proves `8*nu == 0 mod 8`, and exhaustively kernel-verifies all 64 2-cocycle associativity triples plus nontriviality `omega((1,0),(0,1))*omega((0,1),(1,0)) = -1`.
2. **Exact Real Clifford/Pauli Projective Algebra, Kramers Grid & `Z_2 x Z_2` 2-Cocycle Audit (Python `0/0/0`):** certifies `XZ = -ZX`, `T^2 = -I`, `120`-vector Kramers non-collinearity, and `64/64` cocycle associativity.
