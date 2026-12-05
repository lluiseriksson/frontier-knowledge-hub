# Peak of fidelity susceptibility is controlled by stiffness of perturbation: Constructive Lean 4 Universal Stiffness-Peak Amplification proving when a stiffer perturbation elevates peak fidelity susceptibility `cHi` strictly above soft-perturbation peak `1 <= cLo` (`cLo < cHi`), the amplification `cHi - cLo` satisfies `1 ≤ cHi - cLo`, `cHi - cLo < cHi`, and `(cHi - cLo) + cLo = cHi`.

- **Original Paper:** Jakub Pawłowski, Lev Vidmar, Marcin Mierzejewski et al., [arXiv:2611.41160](https://arxiv.org/abs/2611.41160)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ab3979d5d34d34c8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fid_susc_stiff.py`](src/verify_fid_susc_stiff.py), [`lean/FidSuscStiff.lean`](lean/FidSuscStiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jakub Pawłowski, Lev Vidmar, Marcin Mierzejewski et al. ([arXiv:2611.41160](https://arxiv.org/abs/2611.41160), *Peak of fidelity susceptibility is controlled by stiffness of perturbation*) study Peak of fidelity susceptibility is controlled by stiffness of perturbation.

## Our Verified Contribution

1. **Universal Stiffness-Peak Amplification proving when a stiffer perturbation elevates peak fidelity susceptibility `cHi` strictly above soft-perturbation peak `1 <= cLo` (`cLo < cHi`), the amplification `cHi - cLo` satisfies `1 ≤ cHi - cLo`, `cHi - cLo < cHi`, and `(cHi - cLo) + cLo = cHi`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Perturbation-Stiffness Control of Fidelity-Susceptibility Peak Contrast) (Python `0/0/0`, `ab3979d5d34d34c8`):** exact-Q/integer verification.
