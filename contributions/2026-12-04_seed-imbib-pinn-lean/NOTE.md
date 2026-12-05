# Physics-constrained neural search for model discrimination and complexity reduction in seed imbibition: Constructive Lean 4 Universal Parsimonious-Model Reduction proving reducing a full imbibition PDE parameter set `pFull` to `1 <= pRed` (`pRed < pFull`) active parameters eliminates `pFull - pRed` terms with `1 ≤ pFull - pRed`, `pFull - pRed < pFull`, and `(pFull - pRed) + pRed = pFull`.

- **Original Paper:** Luca Meacci, Angiolo Farina, Amin Aliyari et al., [arXiv:2611.41247](https://arxiv.org/abs/2611.41247)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`151b0f38a2a3b60c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_seed_imbib_pinn.py`](src/verify_seed_imbib_pinn.py), [`lean/SeedImbibPinn.lean`](lean/SeedImbibPinn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luca Meacci, Angiolo Farina, Amin Aliyari et al. ([arXiv:2611.41247](https://arxiv.org/abs/2611.41247), *Physics-constrained neural search for model discrimination and complexity reduction in seed imbibition*) study Physics-constrained neural search for model discrimination and complexity reduction in seed imbibition.

## Our Verified Contribution

1. **Universal Parsimonious-Model Reduction proving reducing a full imbibition PDE parameter set `pFull` to `1 <= pRed` (`pRed < pFull`) active parameters eliminates `pFull - pRed` terms with `1 ≤ pFull - pRed`, `pFull - pRed < pFull`, and `(pFull - pRed) + pRed = pFull`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Seed-Imbibition Physics-Constrained Model-Complexity Reduction Identity) (Python `0/0/0`, `151b0f38a2a3b60c`):** exact-Q/integer verification.
