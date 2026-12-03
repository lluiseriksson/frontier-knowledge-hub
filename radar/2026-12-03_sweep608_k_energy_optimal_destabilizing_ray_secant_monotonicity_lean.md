# Sweep #608 — Optimal Destabilizing Ray of K-Energy: Constructive Lean 4 Convex Geodesic Initial-Terminal Slope Sandwich, Secant Monotonicity & Speed-Rescaling Invariance (`arXiv:2612.02007`)

- **Date (UTC):** 2026-12-03T03:40:21Z
- **Original author(s):** Kewei Zhang ([arXiv:2612.02007](https://arxiv.org/abs/2612.02007))
- **Contribution:** `contributions/2026-12-03_k-energy-optimal-destabilizing-ray-secant-monotonicity-lean` (#592)
- **Verification:** Python `0/0/0` (`7635996fa4252bf8`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Convex K-Energy Ray Slope Sandwich & Secant Monotonicity (Lean 4 `3/3`, `0 Classical.choice`):** proves initial-terminal slope sandwich, exact secant-slope monotonicity `(t+2)(E(t+1)-E0) <= (t+1)(E(t+2)-E0)`, and speed-rescaling invariance.
  - **148-Check Convex Ray & Rescaling Audit (`0/0/0`):** verifies 40 convex destabilizing/coercive ray steps and 108 normalized slope rescalings.
