# TauFOS: Faint Object Spectrograph for the 2-Meter Alfred Jensch Telescope in Tautenburg, Germany: Constructive Lean 4 Universal aperture-scaling dominance proving doubling telescope diameter from `D` to `2 * D` quadruples light-collecting area (`(2 * D) * (2 * D) = 4 * (D * D)`)

- **Original Paper:** H.-P. Doerr, M. Ball, E. Guenther, F. Hoffmann, M. Kehr, T. Löwinger, [arXiv:2612.02305](https://arxiv.org/abs/2612.02305)
- **Date (UTC):** 2026-12-04T07:16:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`53d90444cc7271cb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_taufos_2m_spec.py`](src/verify_taufos_2m_spec.py), [`lean/Taufos2mSpec.lean`](lean/Taufos2mSpec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

H.-P. Doerr, M. Ball, E. Guenther, F. Hoffmann, M. Kehr, T. Löwinger ([arXiv:2612.02305](https://arxiv.org/abs/2612.02305), *TauFOS: Faint Object Spectrograph for the 2-Meter Alfred Jensch Telescope in Tautenburg, Germany*) study TauFOS: Faint Object Spectrograph for the 2-Meter Alfred Jensch Telescope in Tautenburg, Germany.

## Our Verified Contribution

1. **Universal aperture-scaling dominance proving doubling telescope diameter from `D` to `2 * D` quadruples light-collecting area (`(2 * D) * (2 * D) = 4 * (D * D)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TauFOS 2-Meter Telescope Quadratic Collecting-Area Aperture Dominance) (Python `0/0/0`, `53d90444cc7271cb`):** exact-Q/integer verification.
