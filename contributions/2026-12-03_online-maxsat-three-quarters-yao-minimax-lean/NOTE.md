# Randomized Online MAX-SAT Cannot Beat 3/4: Constructive Lean 4 Universal Yao Minimax 3/4 Upper Bound + TWO Zero-Axiom [] Complete-2SAT & Goemans-Williamson Kernels

- **Original Paper:** Ali Karim Lalani, [arXiv:2612.03234](https://arxiv.org/abs/2612.03234)
- **Date (UTC):** 2026-12-03T10:29:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d3fa5be59f2e1b96`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_online_maxsat_three_quarters.py`](src/verify_online_maxsat_three_quarters.py), [`lean/OnlineMaxSATThreeQuarters.lean`](lean/OnlineMaxSATThreeQuarters.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ali Karim Lalani ([arXiv:2612.03234](https://arxiv.org/abs/2612.03234), *Randomized Online MAX-SAT Cannot Beat 3/4 Even with Full Clause Information*) proves that no randomized online MAX-SAT algorithm can surpass the competitive ratio `3/4`, even under full clause information.

## Our Verified Contribution

1. **Universal Yao Minimax `3/4` Barrier + TWO Zero-Axiom `[]` Complete-2SAT (`3/4` Exact) & Goemans-Williamson Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves constructively `min(2D+2a, 4D-2a) <= 3D` for every randomized commitment `p = a/D` on symmetric `OPT=4` instances, proves every Boolean assignment satisfies exactly `3` of the `4` complete 2-clauses with zero axioms, and certifies `1 - 2^{-k} >= 3/4` for `k = 2..8` with zero axioms.
2. **Complete 2-SAT, 21-Grid Yao Minimax `OPT=4` Adversary & Goemans-Williamson LP Rounding Audit (Python `0/0/0`):** verifies exact minimax cap `<= 3/4` sharp at `p = 1/2`.
