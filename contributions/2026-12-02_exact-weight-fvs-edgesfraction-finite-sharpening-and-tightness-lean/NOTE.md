# Obstruction Hitting with Exact Weight Constraint: Unconditional Finite-Size Sharpening & Exact Tightness of cl:edgesfraction + Branching/17^k Proofs

- **Original Paper:** Madhumita Kundu, Soumi Nandi, Ashutosh Rai, Sahiba, Saket Saurabh & Roopam Saxena, [arXiv:2612.00751](https://arxiv.org/abs/2612.00751)
- **Date (UTC):** 2026-12-02T21:49:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8a2070ff2f58f2bb`), Lean 4.36.0 `6/6` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_exact_weight_fvs_sharpening.py`](src/verify_exact_weight_fvs_sharpening.py), [`lean/ExactWeightFVSSharpening.lean`](lean/ExactWeightFVSSharpening.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Madhumita Kundu, Soumi Nandi, Ashutosh Rai, Sahiba, Saket Saurabh, and Roopam Saxena ([arXiv:2612.00751](https://arxiv.org/abs/2612.00751), *Parameterized Algorithms for Obstruction Hitting with Exact Weight Constraint*) prove Claim `cl:edgesfraction` (`|E(S_hat)| >= |E(G)| / 4`, yielding randomized `O*(8^k)` Exact Weight FVS in Theorem `thm:ewfvs`), deterministic `O*(1.46558^k)` Exact Weight Vertex Cover (`thm:ewvc`, branching root `rho^3 = rho^2 + 1`), and deterministic `O*(17^k)` Exact Weight FVS (`thm:ewfvs`).

## Our Verified Contribution

1. **Unconditional Finite-Size Sharpening of `cl:edgesfraction` (Lean 4):** Using the exact per-tree Handshaking bound `m + 2*c_ge2 <= a + b` and the no-adjacent-deg-2 contraction forest bound `u + c_ge2 <= b + m + c`, we prove `|E(G')| + 6*c_ge2 + 6*d + 2*b + c <= 3*|E(S_hat)|` and `|E(G)| + 6*c_ge2 + 6*d + 2*b + c <= 4*|E(S_hat)|`. Whenever `G'` is nonempty (`c_ge2 + d >= 1`), `|E(S_hat)| >= (|E(G)| + 6) / 4`, strictly beating `|E(G)| / 4` on every finite instance.
2. **Exact Asymptotic Tightness Family (Lean 4 + Python):** For every `a >= 3`, the explicit simple-graph family `G_a` formed by taking a full binary tree with `a` leaves (`L_2`), subdividing all `a - 3` internal edges (`I_2`), and connecting all `a` leaves to one vertex `s` in `S_hat` satisfies `delta(G_a) = 2`, no adjacent deg-2 vertices in `G'`, `|E(S_hat)| = a`, `|E(G')| = 3a - 6`, `|E(G_a)| = 4a - 6`, exact equality `|E(G_a)| + 6 = 4*|E(S_hat)|`, and endpoint-hit probability `a / (8a - 12) -> 1/8` — proving every constant (`4`, `6`, `1/8`) is unimprovable.
3. **Branching & Compression Proofs:** Zero-axiom exact rational bracket `146557/100000 < rho < 146558/100000` for `rho^3 = rho^2 + 1` (`thm:ewvc`), plus the full inductive binomial proof `sum_{i=0}^k C(k,i) 16^{k-i} = 17^k` (`thm:ewfvs`), audited in pure-stdlib zero-float Python across `23` tightness graphs and `27` multi-component forests.
