# Gaia Data Release 4: A galactic census of stellar magnetic activity: Constructive Lean 4 Universal Rossby-number saturation monotonicity (`p1 <= p2` implies `Ro(p1) <= Ro(p2)` and faster rotators remain in the saturated dynamo regime `p * d <= s * tau`)

- **Original Paper:** E. Distefano, A. C. Lanzafame, A. F. Lanza, S. Messina, I. Pagano, M. Audard, [arXiv:2612.02744](https://arxiv.org/abs/2612.02744)
- **Date (UTC):** 2026-12-04T02:34:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`88686c9141ad758c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_stellar_rossby.py`](src/verify_gaia_stellar_rossby.py), [`lean/GaiaStellarRossby.lean`](lean/GaiaStellarRossby.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

E. Distefano, A. C. Lanzafame, A. F. Lanza, S. Messina, I. Pagano, M. Audard ([arXiv:2612.02744](https://arxiv.org/abs/2612.02744), *Gaia Data Release 4: A galactic census of stellar magnetic activity*) study Gaia Data Release 4: A galactic census of stellar magnetic activity.

## Our Verified Contribution

1. **Universal Rossby-number saturation monotonicity (`p1 <= p2` implies `Ro(p1) <= Ro(p2)` and faster rotators remain in the saturated dynamo regime `p * d <= s * tau`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Stellar Magnetic Activity Rossby Number Ordering) (Python `0/0/0`, `88686c9141ad758c`):** exact-Q/integer verification.
