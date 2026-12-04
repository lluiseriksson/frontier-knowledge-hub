# Sweep #2984 — DiffSAM: Differentiable Simulation with Slack-Enabled Artificial Muscles for Co-Designing Musculoskeletal Robots: Constructive Lean 4 Universal unilateral slack-muscle tension law proving clamped extension `max 0 (L - L0)` vanishes identically IFF the tendon is slack (`L <= L0`), and is strictly positive IFF stretched (`L0 < L`) (`arXiv:2612.00988`)

- **Date (UTC):** 2026-12-04T04:50:41Z
- **Original author(s):** Hiroaki Tanaka, Tomohiko Jimbo, Yoshihiro Mizuno ([arXiv:2612.00988](https://arxiv.org/abs/2612.00988))
- **Contribution:** `contributions/2026-12-03_diffsam-slack-musc-lean` (#2893)
- **Verification:** Python `0/0/0` (`ffae18c8694bcc11`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal unilateral slack-muscle tension law proving clamped extension `max 0 (L - L0)` vanishes identically IFF the tendon is slack (`L <= L0`), and is strictly positive IFF stretched (`L0 < L`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DiffSAM Slack-Enabled Artificial-Muscle Piecewise Tension Activation Equivalence) (`0/0/0`):** exact arithmetic audit (`ffae18c8694bcc11`).
