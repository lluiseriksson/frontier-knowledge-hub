# Cepheid Metallicity in the Leavitt Law (C--MetaLL) survey - XI. Metallicity dependence of period-Wesenheit relations based on Gaia DR4 parallaxes: Constructive Lean 4 Universal Leavitt-Law Scaling proving for positive Wesenheit slope `1 <= slope`, longer pulsation log-period `lp1 < lp2` strictly raises intrinsic Cepheid luminosity `slope * lp1 < slope * lp2` by exact linear step `slope * (lp2 - lp1)`.

- **Original Paper:** V. Ripepi, G. Catanzaro, G. Clementini, M. Marconi, R. Molinaro, I. Musella, E. Trentin, F. Cusano, M. Romaniello, L. Salmeri, T. Sicignano, A. Bhardwaj, S. Leccia, G. De Somma, J. Storm, V. Testa, [arXiv:2612.06011](https://arxiv.org/abs/2612.06011)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9be2c0a8618267b4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cepheids_dr4_pl.py`](src/verify_cepheids_dr4_pl.py), [`lean/CepheidsDr4Pl.lean`](lean/CepheidsDr4Pl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

V. Ripepi, G. Catanzaro, G. Clementini, M. Marconi, R. Molinaro, I. Musella, E. Trentin, F. Cusano, M. Romaniello, L. Salmeri, T. Sicignano, A. Bhardwaj, S. Leccia, G. De Somma, J. Storm, V. Testa ([arXiv:2612.06011](https://arxiv.org/abs/2612.06011), *Cepheid Metallicity in the Leavitt Law (C--MetaLL) survey - XI. Metallicity dependence of period-Wesenheit relations based on Gaia DR4 parallaxes*) study Cepheid Metallicity in the Leavitt Law (C--MetaLL) survey - XI. Metallicity dependence of period-Wesenheit relations based on Gaia DR4 parallaxes.

## Our Verified Contribution

1. **Universal Leavitt-Law Scaling proving for positive Wesenheit slope `1 <= slope`, longer pulsation log-period `lp1 < lp2` strictly raises intrinsic Cepheid luminosity `slope * lp1 < slope * lp2` by exact linear step `slope * (lp2 - lp1)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Cepheid Period-Wesenheit Leavitt-Law Luminosity Monotonicity) (Python `0/0/0`, `9be2c0a8618267b4`):** exact-Q/integer verification.
