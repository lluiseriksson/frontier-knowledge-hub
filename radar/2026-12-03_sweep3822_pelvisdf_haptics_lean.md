# Sweep #3822 — PelviSDF: Pelvic Bone Signed Distance Fields from CT for Real-Time Haptics and Surgical Planning: Constructive Lean 4 Universal haptic contact-penetration law proving any interior bone-contact point (`dIn < 0` on `Int`) yields strictly positive penetration depth `1 <= -dIn`, and separates strictly from any exterior free-space point `0 < dOut` by `dOut - dIn = dOut + (-dIn)` (`arXiv:2612.02386`)

- **Date (UTC):** 2026-12-04T09:44:11Z
- **Original author(s):** Ioanna Stagona, Konstantinos Moustakas ([arXiv:2612.02386](https://arxiv.org/abs/2612.02386))
- **Contribution:** `contributions/2026-12-04_pelvisdf-haptics-lean` (#3722)
- **Verification:** Python `0/0/0` (`94b99a9beb8eeca7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal haptic contact-penetration law proving any interior bone-contact point (`dIn < 0` on `Int`) yields strictly positive penetration depth `1 <= -dIn`, and separates strictly from any exterior free-space point `0 < dOut` by `dOut - dIn = dOut + (-dIn)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (PelviSDF Surgical-Haptics Signed-Distance Penetration-Depth Positivity) (`0/0/0`):** exact arithmetic audit (`94b99a9beb8eeca7`).
