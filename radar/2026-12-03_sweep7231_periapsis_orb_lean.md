# Sweep #7231 — periapsis: A Comprehensive Orbital Fitting Package: Constructive Lean 4 Universal Eccentric-Orbit Excursion proving an eccentric orbit with periapsis `1 <= rPeri` strictly smaller than apoapsis `rApo` (`rPeri < rApo`) spans positive radial excursion `rApo - rPeri` with `1 ≤ rApo - rPeri`, `rApo - rPeri < rApo`, and `(rApo - rPeri) + rPeri = rApo`. (`arXiv:2611.34753`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Evan Kerr, Matthew Whitaker, Anil Seth et al. ([arXiv:2611.34753](https://arxiv.org/abs/2611.34753))
- **Contribution:** `contributions/2026-12-04_periapsis-orb-lean` (#6969)
- **Verification:** Python `0/0/0` (`8c25f67973db85c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Eccentric-Orbit Excursion proving an eccentric orbit with periapsis `1 <= rPeri` strictly smaller than apoapsis `rApo` (`rPeri < rApo`) spans positive radial excursion `rApo - rPeri` with `1 ≤ rApo - rPeri`, `rApo - rPeri < rApo`, and `(rApo - rPeri) + rPeri = rApo`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Keplerian Orbital Periapsis-vs-Apoapsis Radial-Excursion Identity) (`0/0/0`):** exact arithmetic audit (`8c25f67973db85c4`).
