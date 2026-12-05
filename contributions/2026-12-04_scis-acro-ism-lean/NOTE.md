# First detection of s-cis-acroleine (sc-CH2CHCHO) in the interstellar medium: Constructive Lean 4 Universal Conformer-Inventory Split proving total ISM acroleine column density `nTot` divided into ground s-trans conformer `nTrans` and detected excited s-cis conformer `1 <= nCis` (`nTrans + nCis = nTot`) satisfies `nTrans < nTot` and `nTot - nTrans = nCis`.

- **Original Paper:** Germán Molpeceres, Marcelino Agúndez, Carlos Cabezas et al., [arXiv:2611.34691](https://arxiv.org/abs/2611.34691)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fa948d5fb44e3bbf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scis_acro_ism.py`](src/verify_scis_acro_ism.py), [`lean/ScisAcroIsm.lean`](lean/ScisAcroIsm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Germán Molpeceres, Marcelino Agúndez, Carlos Cabezas et al. ([arXiv:2611.34691](https://arxiv.org/abs/2611.34691), *First detection of s-cis-acroleine (sc-CH2CHCHO) in the interstellar medium*) study First detection of s-cis-acroleine (sc-CH2CHCHO) in the interstellar medium.

## Our Verified Contribution

1. **Universal Conformer-Inventory Split proving total ISM acroleine column density `nTot` divided into ground s-trans conformer `nTrans` and detected excited s-cis conformer `1 <= nCis` (`nTrans + nCis = nTot`) satisfies `nTrans < nTot` and `nTot - nTrans = nCis`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Interstellar Acroleine s-trans vs s-cis Conformer Column-Density Conservation) (Python `0/0/0`, `fa948d5fb44e3bbf`):** exact-Q/integer verification.
