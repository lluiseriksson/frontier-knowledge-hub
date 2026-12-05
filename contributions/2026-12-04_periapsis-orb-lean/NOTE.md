# periapsis: A Comprehensive Orbital Fitting Package: Constructive Lean 4 Universal Eccentric-Orbit Excursion proving an eccentric orbit with periapsis `1 <= rPeri` strictly smaller than apoapsis `rApo` (`rPeri < rApo`) spans positive radial excursion `rApo - rPeri` with `1 ≤ rApo - rPeri`, `rApo - rPeri < rApo`, and `(rApo - rPeri) + rPeri = rApo`.

- **Original Paper:** Evan Kerr, Matthew Whitaker, Anil Seth et al., [arXiv:2611.34753](https://arxiv.org/abs/2611.34753)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c25f67973db85c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_periapsis_orb.py`](src/verify_periapsis_orb.py), [`lean/PeriapsisOrb.lean`](lean/PeriapsisOrb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Evan Kerr, Matthew Whitaker, Anil Seth et al. ([arXiv:2611.34753](https://arxiv.org/abs/2611.34753), *periapsis: A Comprehensive Orbital Fitting Package*) study periapsis: A Comprehensive Orbital Fitting Package.

## Our Verified Contribution

1. **Universal Eccentric-Orbit Excursion proving an eccentric orbit with periapsis `1 <= rPeri` strictly smaller than apoapsis `rApo` (`rPeri < rApo`) spans positive radial excursion `rApo - rPeri` with `1 ≤ rApo - rPeri`, `rApo - rPeri < rApo`, and `(rApo - rPeri) + rPeri = rApo`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Keplerian Orbital Periapsis-vs-Apoapsis Radial-Excursion Identity) (Python `0/0/0`, `8c25f67973db85c4`):** exact-Q/integer verification.
