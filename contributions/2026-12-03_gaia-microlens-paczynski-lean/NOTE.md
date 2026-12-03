# Gaia Data Release 4. Microlensing events from all over the sky with photometry, astrometry, and lens masses: Constructive Lean 4 Universal Paczyński microlensing amplification theorem (`A(u)² = (u² + 2)² / (u² * (u² + 4))`)

- **Original Paper:** Ł. Wyrzykowski, Z. Kaczmarek, K. Kruszy{ń}ska, C. Chaudet, L. Mauviard, M. Jabło{ń}ska, [arXiv:2612.04044](https://arxiv.org/abs/2612.04044)
- **Date (UTC):** 2026-12-03T21:00:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`66d984c22fd9c1cb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_microlens_paczynski.py`](src/verify_gaia_microlens_paczynski.py), [`lean/GaiaMicrolensPaczynski.lean`](lean/GaiaMicrolensPaczynski.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ł. Wyrzykowski, Z. Kaczmarek, K. Kruszy{ń}ska, C. Chaudet, L. Mauviard, M. Jabło{ń}ska ([arXiv:2612.04044](https://arxiv.org/abs/2612.04044), *Gaia Data Release 4. Microlensing events from all over the sky with photometry, astrometry, and lens masses*) study Gaia Data Release 4. Microlensing events from all over the sky with photometry, astrometry, and lens masses.

## Our Verified Contribution

1. **Universal Paczyński microlensing amplification theorem (`A(u)² = (u² + 2)² / (u² * (u² + 4))`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Gravitational Microlensing: Exact Paczyński Amplification Identity `A(u) > 1`) (Python `0/0/0`, `66d984c22fd9c1cb`):** exact-Q/integer verification.
