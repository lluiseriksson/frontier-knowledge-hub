# Global Nash Convergence Updates: Unconditional (d-N)/d Sharpening & Tightness of eq:residual-comparison + Zero-Axiom prop:exact-descent & lem:cyclic-return

- **Original Paper:** Qinyou Wang, [arXiv:2612.00811](https://arxiv.org/abs/2612.00811)
- **Date (UTC):** 2026-12-02T21:49:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e11cbe0fa4eac5eb`), Lean 4.36.0 `8/8` (`0 Classical.choice`, `5` axiom-free)
- **Files:** [`src/verify_nash_residual_sharpening.py`](src/verify_nash_residual_sharpening.py), [`lean/NashResidualSharpening.lean`](lean/NashResidualSharpening.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qinyou Wang ([arXiv:2612.00811](https://arxiv.org/abs/2612.00811), *Polynomial-Time Continuous Updates for Global Nash Convergence in Finite Games*) introduces the normalized squared-regret residual `Phi(x) = V(x)/d` (`eq:residuals`, `d = sum_i |A_i|`, intrinsic dimension `D = sum_i (|A_i| - 1) = d - N`), proves `J^2 / d <= Phi <= J^2` (`eq:residual-comparison`), and uses Proposition `prop:exact-descent` (semiconjugacy `T^n o O = O o H^n`, section formula `T = O o H o K`) and Lemma `lem:cyclic-return` (`T^n = B H^{n-1} A`, `H^n = A T^{n-1} B`) to transfer global point convergence.

## Our Verified Contribution

1. **Unconditional `(D/d) = (d - N)/d` Sharpening of `eq:residual-comparison` (Lean 4):** Because every player `i` satisfies the expected-regret balance `sum_a x_{i,a} g_{ia}(x) = 0` with `x_{i,a} >= 0` and `sum_a x_{i,a} > 0`, we prove constructively (`player_has_nonpositive_regret`) that EVERY player has at least one action with `g_{ia}(x) <= 0` (`[g_{ia}]_+ = 0`). Summing over all `N` players proves `V(x) <= D * J(x)^2 = (d - N) * J(x)^2`, tightening `Phi(x) <= J(x)^2` unconditionally to `Phi(x) <= ((d - N)/d) * J(x)^2` (a factor-`1/2` improvement for every `2x2` bimatrix game!).
2. **Exact Tightness of Both Endpoints (Lean 4 + Python):** Both `Phi = (1/d) J^2` and `Phi = ((d-N)/d) J^2` are attained with exact equality in explicit finite games with payoffs in `[0, 1]` (certified with zero axioms for `2x2` and audited across `804` rational profiles on Matching Pennies, Coordination, Battle of the Sexes, and `3x3` RPS plus `9` `(N, m)` multi-player families).
3. **Zero-Axiom Dynamical Proofs (Lean 4):** Completely axiom-free (`[]`) constructive proofs of BOTH Proposition `prop:exact-descent` (`T^n o O = O o H^n` and `T = O o H o K`) AND Lemma `lem:cyclic-return` (`(B o A)^{n+1} = B o (A o B)^n o A` and `(A o B)^{n+1} = A o (B o A)^n o B` for all `n`), audited for `n = 1..15`.
