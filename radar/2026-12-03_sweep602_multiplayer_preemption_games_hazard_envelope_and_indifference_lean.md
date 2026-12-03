# Sweep #602 — Symmetric Multiplayer Preemption Games: Constructive Lean 4 Aggregate First-Stopping Hazard Envelope (1, 2], N-Player Intensity Decay & Fudenberg-Tirole Indifference (`arXiv:2612.01589`)

- **Date (UTC):** 2026-12-03T03:40:20Z
- **Original author(s):** Soren Christensen & Facundo Oliu ([arXiv:2612.01589](https://arxiv.org/abs/2612.01589))
- **Contribution:** `contributions/2026-12-03_multiplayer-preemption-games-hazard-envelope-and-indifference-lean` (#586)
- **Verification:** Python `0/0/0` (`61024d4a64d850ae`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Multiplayer Preemption Hazard Envelope `(1, 2]` & Indifference (Lean 4 `4/4`, `0 Classical.choice`):** proves individual intensity decay, strict monotonicity and `(1, 2]` envelope of `N/(N-1)` (doubling iff `N=2`), Fudenberg-Tirole indifference, and collision monotonicity.
  - **`N = 2..30` Preemption Equilibrium Audit (`0/0/0`):** verifies 87 `N`-player hazard checks and exact discrete preemption rent dissipation.
