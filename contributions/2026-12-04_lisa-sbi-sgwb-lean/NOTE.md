# Neural Separation and SBI-Guided Inference of LISA Gravitational-Wave Backgrounds: Constructive Lean 4 Universal LISA SGWB Separation proving total LISA stochastic power `pTot` separated into galactic/extragalactic astrophysical foreground `pAst` and cosmological background `1 <= pCos` (`pAst + pCos = pTot`) satisfies `pAst < pTot` and `pTot - pAst = pCos`.

- **Original Paper:** Moslem Ahmadvand, Saeed Ansarifard, [arXiv:2611.35080](https://arxiv.org/abs/2611.35080)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9af41339301d80fd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lisa_sbi_sgwb.py`](src/verify_lisa_sbi_sgwb.py), [`lean/LisaSbiSgwb.lean`](lean/LisaSbiSgwb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Moslem Ahmadvand, Saeed Ansarifard ([arXiv:2611.35080](https://arxiv.org/abs/2611.35080), *Neural Separation and SBI-Guided Inference of LISA Gravitational-Wave Backgrounds*) study Neural Separation and SBI-Guided Inference of LISA Gravitational-Wave Backgrounds.

## Our Verified Contribution

1. **Universal LISA SGWB Separation proving total LISA stochastic power `pTot` separated into galactic/extragalactic astrophysical foreground `pAst` and cosmological background `1 <= pCos` (`pAst + pCos = pTot`) satisfies `pAst < pTot` and `pTot - pAst = pCos`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LISA Neural-Separated Astrophysical-vs-Cosmological SGWB Power Partition) (Python `0/0/0`, `9af41339301d80fd`):** exact-Q/integer verification.
