# Sweep #546 — Geodesic Matern Kernels (prop:window): Constructive Lean 4 Universal 3-Point CND for d and d^2 (Heron SOS) & Sharp 4-Point Star K_{1,3} Counterexample (`arXiv:2612.02198`)

- **Date (UTC):** 2026-12-03T01:47:29Z
- **Original author(s):** Zhaohui Li ([arXiv:2612.02198](https://arxiv.org/abs/2612.02198))
- **Contribution:** `contributions/2026-12-03_geodesic-matern-cnd-3point-heron-sos-and-4point-star-sharpness-lean` (#530)
- **Verification:** Python `0/0/0` (`7e36fd805a0d37c5`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 3-Point CND (`d` & `d^2` via Heron SOS) + Sharp `n=4` Star Witness (Lean 4 `4/4`, `0 Classical.choice`):** proves every 3-point metric satisfies CND for `d` and `d^2`, while `K_{1,3}` gives `q(d^2)=+6>0` at `n=4`.
  - **4,655-Check Geodesic Matérn CND Audit (`0/0/0`):** exhaustively verifies 4,655 3-point metrics and the `K_{1,3}` sharp witness.
