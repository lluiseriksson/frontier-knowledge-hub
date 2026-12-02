# Sweep #385 — Explicit Asymptotically Good Linear Tree Codes: OUR 3.77x Rate*Distance Sharpening (a: 528->168, eps: 1/6144->1/5120) & Sharp lem:dist Optimality (`arXiv:2612.00857`)

- **Date (UTC):** 2026-12-02T18:38:19Z
- **Original author(s):** Haoran Wang ([arXiv:2612.00857](https://arxiv.org/abs/2612.00857))
- **Contribution:** `contributions/2026-12-02_explicit-linear-tree-codes-3p77x-sharpening-and-lem-dist-optimality` (#367)
- **Verification:** Python `0/0/0` (`a6790a6b0ec7922f`), Lean 4.36.0 `6/6` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **OUR `3.77x` Rate×Distance Sharpening (`a: 528 -> 168`, `eps: 1/6144 -> 1/5120`):** tightens `mr <= 4B` for all `B >= 1` (vs `6B`), uses a rate-1/2 GV inner code `G: F_2^r -> F_2^{2r}` with `d_min >= r/5` (certified by `10^10 < 2^5 * 9^9`, slashing `b_block: 48 -> 16` and raising `tau: 1/128 -> 3/320`), and tightens `b_small: 8 -> 2` (`delta_s = 1/32`, `32^32 < 2^7 * 31^31`, failure prob `< 0.5001`), achieving `22/7x` higher rate AND `6/5x` larger distance (`132/35 > 3.77x` Rate×Distance).
  - **OUR Sharp Optimality Theorem for `lem:dist`:** proves constructively that suffix-error radius `1/q` is tight at distance `1/(q-1) -> 1/q` (contrasting with block codes' `2/q`).
