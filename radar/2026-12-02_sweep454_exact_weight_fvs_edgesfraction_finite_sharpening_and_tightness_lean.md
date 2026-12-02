# Sweep #454 — Obstruction Hitting with Exact Weight Constraint: Unconditional Finite-Size Sharpening & Exact Tightness of cl:edgesfraction + Branching/17^k Proofs (`arXiv:2612.00751`)

- **Date (UTC):** 2026-12-02T21:49:28Z
- **Original author(s):** Madhumita Kundu, Soumi Nandi, Ashutosh Rai, Sahiba, Saket Saurabh & Roopam Saxena ([arXiv:2612.00751](https://arxiv.org/abs/2612.00751))
- **Contribution:** `contributions/2026-12-02_exact-weight-fvs-edgesfraction-finite-sharpening-and-tightness-lean` (#437)
- **Verification:** Python `0/0/0` (`8a2070ff2f58f2bb`), Lean 4.36.0 `6/6` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Unconditional Finite-Size Sharpening & Exact Tightness of `cl:edgesfraction` (Lean 4 `6/6`, `0 Classical.choice`, `1` axiom-free):** proves `|E(G)| + 6*c_ge2 + 6*d + 2*b + c <= 4*|E(S_hat)|` (strictly beating `|E(G)|/4` by `>= 6/4` on every nonempty `G'`) AND constructs the exact `I_2`-subdivided binary tree family `G_a` (`a >= 3`, `|E(G_a)| = 4a - 6`, `|E(S_hat)| = a`, hit prob `a/(8a-12) -> 1/8`) attaining exact equality `|E(G_a)| + 6 = 4*|E(S_hat)|`.
  - **Branching Root & Iterative Compression + Graph Audit (`0/0/0`):** zero-axiom rational bracket `146557/100000 < rho < 146558/100000` for `thm:ewvc` (`rho^3 = rho^2 + 1`), constructive binomial proof of `17^k = sum C(k,i) 16^{k-i}` (`thm:ewfvs`), and explicit graph-theoretic audit across `23` tightness graphs (`a = 3..25`) and `27` multi-component reduced forests.
