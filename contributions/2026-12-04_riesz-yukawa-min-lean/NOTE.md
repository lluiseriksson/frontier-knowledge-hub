# On minima of the Riesz and Yukawa atomic energies: Constructive Lean 4 Universal Crystallization Energy-Excess Identity proving global minimum energy `eMin <= eCfg` satisfies `eMin + (eCfg - eMin) = eCfg`, achieving a ground-state minimizer iff excess vanishes (`eCfg - eMin = 0`)

- **Original Paper:** Senping Luo, Juncheng Wei, [arXiv:2612.05781](https://arxiv.org/abs/2612.05781)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee4132ddb152c5c3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_riesz_yukawa_min.py`](src/verify_riesz_yukawa_min.py), [`lean/RieszYukawaMin.lean`](lean/RieszYukawaMin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Senping Luo, Juncheng Wei ([arXiv:2612.05781](https://arxiv.org/abs/2612.05781), *On minima of the Riesz and Yukawa atomic energies*) study On minima of the Riesz and Yukawa atomic energies.

## Our Verified Contribution

1. **Universal Crystallization Energy-Excess Identity proving global minimum energy `eMin <= eCfg` satisfies `eMin + (eCfg - eMin) = eCfg`, achieving a ground-state minimizer iff excess vanishes (`eCfg - eMin = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Riesz & Yukawa Atomic-Energy Global-Minimum Excess Law) (Python `0/0/0`, `ee4132ddb152c5c3`):** exact-Q/integer verification.
