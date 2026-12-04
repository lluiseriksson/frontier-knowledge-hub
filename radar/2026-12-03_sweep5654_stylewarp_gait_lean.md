# Sweep #5654 — StyleWarp: Phase-Aligned Gait Models for Stylized, Velocity-Controllable Robot Locomotion: Constructive Lean 4 Universal Periodic-Gait Phase Invariance proving advancing phase `phi` by any integer number `k` of stride cycles `P >= 1` leaves wrapped gait phase identically unchanged `(phi + k * P) % P = phi % P` inside `[0, P)` (`arXiv:2612.06111`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** David Müller, Sammy Christen, Dario Mylonopoulos, Moritz Bächer ([arXiv:2612.06111](https://arxiv.org/abs/2612.06111))
- **Contribution:** `contributions/2026-12-04_stylewarp-gait-lean` (#5490)
- **Verification:** Python `0/0/0` (`54c09b554e066232`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Periodic-Gait Phase Invariance proving advancing phase `phi` by any integer number `k` of stride cycles `P >= 1` leaves wrapped gait phase identically unchanged `(phi + k * P) % P = phi % P` inside `[0, P)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (StyleWarp Periodic Gait Phase-Wrapping Modular Invariance) (`0/0/0`):** exact arithmetic audit (`54c09b554e066232`).
