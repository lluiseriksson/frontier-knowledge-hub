# Heterogeneous Bootstrap Percolation & Seed Barriers: Constructive Lean 4 Lemma lem:ae-contraction (eq:ae-Lambda) & Zero-Axiom Cascade Seed-Barrier Invariance

- **Original Paper:** Aleksandr Rodionov, [arXiv:2612.00492](https://arxiv.org/abs/2612.00492)
- **Date (UTC):** 2026-12-03T01:47:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a4b29e601d13dff7`), Lean 4.36.0 `2/2` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_bootstrap_seed_barriers.py`](src/verify_bootstrap_seed_barriers.py), [`lean/BootstrapPercolationBarriers.lean`](lean/BootstrapPercolationBarriers.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aleksandr Rodionov ([arXiv:2612.00492](https://arxiv.org/abs/2612.00492), *Seed barriers and ignition windows for bootstrap percolation with heterogeneous thresholds*) establishes the contraction estimate `Lemma lem:ae-contraction` (`eq:ae-Lambda`: `A_L <= Γ(b_cap + u_0 K)/ε`, `A_F <= u_0(K + Λ)`) and studies seed barriers and ignition windows for heterogeneous-threshold bootstrap percolation.

## Our Verified Contribution

1. **Denominator-Free `Lemma lem:ae-contraction` (`eq:ae-Lambda`) & Zero-Axiom Seed-Barrier Invariance (Lean 4):** Proves constructively (`0 Classical.choice`): (a) for ALL `u_0, Γ >= 0` with `ε = D - Γ(1 + u_0) >= 0`, `A_F <= u_0(K + A_L)` and `D A_L <= b_cap Γ + Γ(A_F + A_L)` imply `ε A_L <= Γ(b_cap + u_0 K)` and `ε A_F <= u_0(ε K + Γ(b_cap + u_0 K))`; AND (b) with **ZERO axioms (`[]`)** for ANY graph `adj` and ANY heterogeneous threshold map `thresh : Nat -> Nat`, proves cascade extensivity, monotonicity, AND permanent seed-barrier invariance (`barrier-closed S => forall t, cascade t S = S`)!
2. **324-Case Exact Rational `eq:ae-Lambda` & 512-Subset Grid Barrier Audit (Python `0/0/0`):** Audits `324` exact `Fraction` contraction systems (including tightness!) plus all `512` subsets & `666` monotonicity + barrier-ignition checks on a heterogeneous-threshold `3x3` grid.
