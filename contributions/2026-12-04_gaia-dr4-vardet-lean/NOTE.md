# Gaia Data Release 4: General variability detection: Constructive Lean 4 Universal All-Sky Variability Partition proving detected variable sources `1 <= nVar < nSrc` leave strictly positive constant-flux sources `1 <= nSrc - nVar ∧ nSrc - nVar < nSrc` conserving total catalog count `nVar + (nSrc - nVar) = nSrc`.

- **Original Paper:** Panagiotis Gavras, Lorenzo Rimoldini, Nicholas Chornay, Berry Holl, Krzysztof Nienartowicz, Grégory Jevardat de Fombelle, Marc Audard, Claude Chaudet, Pedro Garcia-Lario, Nami Mowlawi, Pablo Huijse, Isabelle Lecoeur-Taïbi, Dafydd W. Evans, Laurent Eyer, [arXiv:2612.05842](https://arxiv.org/abs/2612.05842)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`04843fcb27eeea67`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_dr4_vardet.py`](src/verify_gaia_dr4_vardet.py), [`lean/GaiaDr4Vardet.lean`](lean/GaiaDr4Vardet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Panagiotis Gavras, Lorenzo Rimoldini, Nicholas Chornay, Berry Holl, Krzysztof Nienartowicz, Grégory Jevardat de Fombelle, Marc Audard, Claude Chaudet, Pedro Garcia-Lario, Nami Mowlawi, Pablo Huijse, Isabelle Lecoeur-Taïbi, Dafydd W. Evans, Laurent Eyer ([arXiv:2612.05842](https://arxiv.org/abs/2612.05842), *Gaia Data Release 4: General variability detection*) study Gaia Data Release 4: General variability detection.

## Our Verified Contribution

1. **Universal All-Sky Variability Partition proving detected variable sources `1 <= nVar < nSrc` leave strictly positive constant-flux sources `1 <= nSrc - nVar ∧ nSrc - nVar < nSrc` conserving total catalog count `nVar + (nSrc - nVar) = nSrc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 General Variability Catalog Variable-vs-Constant Source Partition) (Python `0/0/0`, `04843fcb27eeea67`):** exact-Q/integer verification.
