# Sweep #7223 — Azimuth Pointing and Momentum Management for a Lightweight High-Altitude Balloon Payload: Constructive Lean 4 Universal Momentum-Budget Conservation proving reaction-wheel angular-momentum capacity `hCap` split into active azimuth storage `hUse` and unsaturation headroom `1 <= hMar` (`hUse + hMar = hCap`) satisfies `hUse < hCap` and `hCap - hUse = hMar`. (`arXiv:2611.34817`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Yorgo Abou Haidar, James Richard Forbes, Andrew Higgins et al. ([arXiv:2611.34817](https://arxiv.org/abs/2611.34817))
- **Contribution:** `contributions/2026-12-04_balloon-az-mom-lean` (#6961)
- **Verification:** Python `0/0/0` (`148a02209ae4f958`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Momentum-Budget Conservation proving reaction-wheel angular-momentum capacity `hCap` split into active azimuth storage `hUse` and unsaturation headroom `1 <= hMar` (`hUse + hMar = hCap`) satisfies `hUse < hCap` and `hCap - hUse = hMar`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Lightweight High-Altitude Balloon Reaction-Wheel Momentum Headroom Bound) (`0/0/0`):** exact arithmetic audit (`148a02209ae4f958`).
