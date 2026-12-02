# Sweep #376 — A Simple PTAS for Square-Free 2-Matching: Pivot-Centered O-Degree Compression Theorem Slashing Exponent Constant c from 1457 to 322 (>4.52x, K_eps Smaller by 3^{2270/eps}) & Gallai Formalization (`arXiv:2612.02081`)

- **Date (UTC):** 2026-12-02T17:49:41Z
- **Original author(s):** Takashi Noguchi & Tatsuya Terao (Kyoto University) ([arXiv:2612.02081](https://arxiv.org/abs/2612.02081))
- **Contribution:** `contributions/2026-12-02_square-free-2matching-ptas-pivot-o-degree-compression-1457-to-322` (#358)
- **Verification:** Python `0/0/0` (`57811b3ca207ca4f`), Lean 4.36.0 `6/6` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **OUR Unconditional Pivot-Centered `O`-Degree Compression Theorem (`c: 1457 -> 322`, `> 4.5248x` Exponent Reduction):** centering balls on the shared pivot `v(u)` of `S_u = {u v(u), v(u) w(u)}` shrinks disjointness radius from `B_H(u, 3)` (`dist >= 7`) to `B_H(v(u), 2)` (`dist >= 5`), and injecting covered deficient vertices `x |-> (v(x) -> x)` into directed `O`-edges leaving `B_H(v(u), 4)` (using `d_O(y) <= 2`) slashes `c` from `2*3^6 - 1 = 1457` to `2*(2*3^4 - 1) = 322`—shrinking `K_eps` from `3^{ceil(2914/eps)}` to `3^{ceil(644/eps)}` (factor `3^{2270/eps}`)!
  - **Lemma 7 Micro-Audit + Exhaustive Verification of All 3 `lem:local-exchange` Branches (including Case 2-(b)):** notes the unintroduced edge `f in D` at line 521 (fixed via `d_N(x) <= 2`) and verifies strict `Phi`-monotonicity across Case 1, Case 2-(a), and Case 2-(b).
  - **Formal Gallai Identity (`nu_4 + rho_4 = 2|V|`), Cover PTAS Transfer & `59/48` / `9/7` Ratios:** verified exhaustively on 6 graphs (`C_5, K_4, W_5, K_{3,3}, prism, K_5`) and proved in zero-`Classical.choice` Lean 4.36.0 (`6/6`, `2` axiom-free).
