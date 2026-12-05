# QUELLS: Detecting Strong-Lensing Echoes in Unresolved Quasar Light Curves: Constructive Lean 4 Universal Autocorrelation-Lag Overlap proving a lensing time-delay lag `1 <= dt` strictly shorter than monitoring baseline `tBase` (`dt < tBase`) leaves `tBase - dt` overlapping echo epochs with `1 ≤ tBase - dt`, `tBase - dt < tBase`, and `(tBase - dt) + dt = tBase`.

- **Original Paper:** Júlia Laguna-Miralles, Vasily Belokurov, Miles Cranmer et al., [arXiv:2611.38153](https://arxiv.org/abs/2611.38153)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d0c83160fe4e4f7d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quells_echo.py`](src/verify_quells_echo.py), [`lean/QuellsEcho.lean`](lean/QuellsEcho.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Júlia Laguna-Miralles, Vasily Belokurov, Miles Cranmer et al. ([arXiv:2611.38153](https://arxiv.org/abs/2611.38153), *QUELLS: Detecting Strong-Lensing Echoes in Unresolved Quasar Light Curves*) study QUELLS: Detecting Strong-Lensing Echoes in Unresolved Quasar Light Curves.

## Our Verified Contribution

1. **Universal Autocorrelation-Lag Overlap proving a lensing time-delay lag `1 <= dt` strictly shorter than monitoring baseline `tBase` (`dt < tBase`) leaves `tBase - dt` overlapping echo epochs with `1 ≤ tBase - dt`, `tBase - dt < tBase`, and `(tBase - dt) + dt = tBase`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (QUELLS Unresolved-Quasar Strong-Lensing Time-Delay Echo Overlap Conservation) (Python `0/0/0`, `d0c83160fe4e4f7d`):** exact-Q/integer verification.
