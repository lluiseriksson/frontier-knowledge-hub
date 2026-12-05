# Sweep #7236 — First detection of s-cis-acroleine (sc-CH2CHCHO) in the interstellar medium: Constructive Lean 4 Universal Conformer-Inventory Split proving total ISM acroleine column density `nTot` divided into ground s-trans conformer `nTrans` and detected excited s-cis conformer `1 <= nCis` (`nTrans + nCis = nTot`) satisfies `nTrans < nTot` and `nTot - nTrans = nCis`. (`arXiv:2611.34691`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Germán Molpeceres, Marcelino Agúndez, Carlos Cabezas et al. ([arXiv:2611.34691](https://arxiv.org/abs/2611.34691))
- **Contribution:** `contributions/2026-12-04_scis-acro-ism-lean` (#6974)
- **Verification:** Python `0/0/0` (`fa948d5fb44e3bbf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Conformer-Inventory Split proving total ISM acroleine column density `nTot` divided into ground s-trans conformer `nTrans` and detected excited s-cis conformer `1 <= nCis` (`nTrans + nCis = nTot`) satisfies `nTrans < nTot` and `nTot - nTrans = nCis`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Interstellar Acroleine s-trans vs s-cis Conformer Column-Density Conservation) (`0/0/0`):** exact arithmetic audit (`fa948d5fb44e3bbf`).
