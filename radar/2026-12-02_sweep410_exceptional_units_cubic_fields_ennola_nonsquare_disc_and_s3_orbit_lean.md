# Sweep #410 — Exceptional Units in Cubic Fields (Nagell/Niklasch/Leutbecher-Martinet): Constructive Lean 4 Consecutive-Square Non-Galois Proof for Ennola's K_t & S_3 Orbit Audit (`arXiv:2612.01250`)

- **Date (UTC):** 2026-12-02T19:50:51Z
- **Original author(s):** Junyu Lu ([arXiv:2612.01250](https://arxiv.org/abs/2612.01250))
- **Contribution:** `contributions/2026-12-02_exceptional-units-cubic-fields-ennola-nonsquare-disc-and-s3-orbit-lean` (#393)
- **Verification:** Python `0/0/0` (`2bf008a0ff433aef`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Lean 4 Consecutive-Square Non-Galois Proof (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves `disc(f_t) = (t^2 + 3t - 1)^2 - 32` identically for Ennola's cubic `f_t(X) = X(X-1)(X+t) - 1`, and proves constructively that `(t^2+3t-2)^2 < disc(f_t) < (t^2+3t-1)^2` for EVERY `t >= 3` (hence strictly positive and NEVER a square -> totally real & non-Galois for ALL `t >= 3`!), plus 3-real-root isolation & `t=1 -> -23`, `t=2 -> 49`, `t=3 -> 257`.
  - **Exact Pure-`Z` Multiplication-Matrix Norm Audit:** verifies all `6` `S_3` associates of `theta_t` in `Z[theta_t]` have exact norm `+-1` across `t = 3..25` (`138` norm checks).
