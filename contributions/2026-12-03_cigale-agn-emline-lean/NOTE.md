# AGN broad and narrow emission lines in spectro-photometric CIGALE software: Constructive Lean 4 Universal AGN SED-flux bias theorem proving omitting broad (`fb`) and narrow (`fn`) emission lines from total flux `fc + fb + fn` underestimates rest-UV/optical flux by exact residual `fb + fn`

- **Original Paper:** Emiliano Merlin, Borja P\'erez-D\'iaz, Amelia Vietri, Lorenzo Napolitano, Andrea Grazian, Hao Zhang, [arXiv:2612.02584](https://arxiv.org/abs/2612.02584)
- **Date (UTC):** 2026-12-04T04:50:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1fbabdbfce6ba970`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cigale_agn_emline.py`](src/verify_cigale_agn_emline.py), [`lean/CigaleAgnEmline.lean`](lean/CigaleAgnEmline.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Emiliano Merlin, Borja P\'erez-D\'iaz, Amelia Vietri, Lorenzo Napolitano, Andrea Grazian, Hao Zhang ([arXiv:2612.02584](https://arxiv.org/abs/2612.02584), *AGN broad and narrow emission lines in spectro-photometric CIGALE software*) study AGN broad and narrow emission lines in spectro-photometric CIGALE software.

## Our Verified Contribution

1. **Universal AGN SED-flux bias theorem proving omitting broad (`fb`) and narrow (`fn`) emission lines from total flux `fc + fb + fn` underestimates rest-UV/optical flux by exact residual `fb + fn` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CIGALE Spectro-Photometric AGN Continuum-Plus-Emission-Line Flux Budget) (Python `0/0/0`, `1fbabdbfce6ba970`):** exact-Q/integer verification.
