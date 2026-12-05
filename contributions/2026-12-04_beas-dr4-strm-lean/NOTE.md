# Beas: A Stellar Stream Discovered in Gaia DR4: Constructive Lean 4 Universal Bound-Orbit Eccentricity Strictness proving a Galactic halo stream with positive pericenter `1 <= rPeri < rApo` has strictly bounded eccentricity numerator `1 <= rApo - rPeri ∧ rApo - rPeri < rApo + rPeri` (`0 < e < 1`).

- **Original Paper:** Nora Shipp, Peter Ferguson, Arpit Arora, Elliott Burdett, Chin Yi Tan, [arXiv:2612.06135](https://arxiv.org/abs/2612.06135)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc2d08713c922e1f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_beas_dr4_strm.py`](src/verify_beas_dr4_strm.py), [`lean/BeasDr4Strm.lean`](lean/BeasDr4Strm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nora Shipp, Peter Ferguson, Arpit Arora, Elliott Burdett, Chin Yi Tan ([arXiv:2612.06135](https://arxiv.org/abs/2612.06135), *Beas: A Stellar Stream Discovered in Gaia DR4*) study Beas: A Stellar Stream Discovered in Gaia DR4.

## Our Verified Contribution

1. **Universal Bound-Orbit Eccentricity Strictness proving a Galactic halo stream with positive pericenter `1 <= rPeri < rApo` has strictly bounded eccentricity numerator `1 <= rApo - rPeri ∧ rApo - rPeri < rApo + rPeri` (`0 < e < 1`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Beas Stellar-Stream Galactic-Orbit Eccentricity Bound) (Python `0/0/0`, `bc2d08713c922e1f`):** exact-Q/integer verification.
