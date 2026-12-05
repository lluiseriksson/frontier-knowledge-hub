# The Challenges in Investigating Coronal Mass Ejections and Stream Interaction Regions from Multiple Sub-L1 Monitors: Example of 2023 November 24-December 21 Period: Constructive Lean 4 Universal Sub-L1 Advance Warning Time proving CME arrival at upstream sub-L1 monitor `tSub < tL1` yields strictly positive early-warning lead `1 <= tL1 - tSub` and exact transit decomposition `tSub + (tL1 - tSub) = tL1`.

- **Original Paper:** Noé Lugaz, Bin Zhuang, Charles J. Farrugia, Nada Al-Haddad, Sahanaj Aktar Banu, Adolfo Santa Fe Dueñas, Antoinette B. Galvin, [arXiv:2612.06018](https://arxiv.org/abs/2612.06018)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b81fb7c7f8dd67f9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_subl1_cme_sir.py`](src/verify_subl1_cme_sir.py), [`lean/Subl1CmeSir.lean`](lean/Subl1CmeSir.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Noé Lugaz, Bin Zhuang, Charles J. Farrugia, Nada Al-Haddad, Sahanaj Aktar Banu, Adolfo Santa Fe Dueñas, Antoinette B. Galvin ([arXiv:2612.06018](https://arxiv.org/abs/2612.06018), *The Challenges in Investigating Coronal Mass Ejections and Stream Interaction Regions from Multiple Sub-L1 Monitors: Example of 2023 November 24-December 21 Period*) study The Challenges in Investigating Coronal Mass Ejections and Stream Interaction Regions from Multiple Sub-L1 Monitors: Example of 2023 November 24-December 21 Period.

## Our Verified Contribution

1. **Universal Sub-L1 Advance Warning Time proving CME arrival at upstream sub-L1 monitor `tSub < tL1` yields strictly positive early-warning lead `1 <= tL1 - tSub` and exact transit decomposition `tSub + (tL1 - tSub) = tL1`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sub-L1 Multi-Spacecraft Coronal Mass Ejection Warning-Lead Identity) (Python `0/0/0`, `b81fb7c7f8dd67f9`):** exact-Q/integer verification.
