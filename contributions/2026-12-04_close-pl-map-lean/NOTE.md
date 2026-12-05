# Revisiting discrete mappings for the orbital evolution of closely spaced planets: Constructive Lean 4 Universal Adjacent-Orbit Spacing Conservation proving two coplanar planets with inner semimajor axis `1 <= aIn` strictly inside outer axis `aOut` (`aIn < aOut`) have positive orbital spacing `1 ≤ aOut - aIn`, `aOut - aIn < aOut`, and `(aOut - aIn) + aIn = aOut`.

- **Original Paper:** Supawich Trongdee, Daniel Tamayo, [arXiv:2611.41872](https://arxiv.org/abs/2611.41872)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b212f445f4854c06`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_close_pl_map.py`](src/verify_close_pl_map.py), [`lean/ClosePlMap.lean`](lean/ClosePlMap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Supawich Trongdee, Daniel Tamayo ([arXiv:2611.41872](https://arxiv.org/abs/2611.41872), *Revisiting discrete mappings for the orbital evolution of closely spaced planets*) study Revisiting discrete mappings for the orbital evolution of closely spaced planets.

## Our Verified Contribution

1. **Universal Adjacent-Orbit Spacing Conservation proving two coplanar planets with inner semimajor axis `1 <= aIn` strictly inside outer axis `aOut` (`aIn < aOut`) have positive orbital spacing `1 ≤ aOut - aIn`, `aOut - aIn < aOut`, and `(aOut - aIn) + aIn = aOut`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Closely-Spaced Exoplanet Pair Semimajor-Axis Separation Bound) (Python `0/0/0`, `b212f445f4854c06`):** exact-Q/integer verification.
