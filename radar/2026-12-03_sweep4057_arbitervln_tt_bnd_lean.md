# Sweep #4057 — ArbiterVLN: Bounded Test-Time Arbitration for Vision-and-Language Navigation: Constructive Lean 4 Universal test-time arbitration cap proving any VLN episode invoking `u <= B` bounded arbitration steps preserves exact remaining budget `u + (B - u) = B` (`arXiv:2612.01567`)

- **Date (UTC):** 2026-12-04T09:45:04Z
- **Original author(s):** Haoyu Wang, Haitao He, Qinggang Meng ([arXiv:2612.01567](https://arxiv.org/abs/2612.01567))
- **Contribution:** `contributions/2026-12-04_arbitervln-tt-bnd-lean` (#3957)
- **Verification:** Python `0/0/0` (`557cb7b936b098e4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal test-time arbitration cap proving any VLN episode invoking `u <= B` bounded arbitration steps preserves exact remaining budget `u + (B - u) = B` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ArbiterVLN Bounded Test-Time Arbitration Budget Conservation) (`0/0/0`):** exact arithmetic audit (`557cb7b936b098e4`).
