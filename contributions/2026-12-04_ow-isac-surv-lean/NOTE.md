# A Survey on Optical Wireless Integrated Sensing and Communication: Constructive Lean 4 Universal Optical-Power Resource Partition proving communication optical power `pCom <= pTot` and co-designed sensing power `pTot - pCom` conserve total eye-safe transmit budget `pCom + (pTot - pCom) = pTot`, reducing to communication-only mode iff `pCom = pTot`.

- **Original Paper:** Chen Chen, Yungui Nie, Tiantian Chu, Zuzheng Wang, Zhihong Zeng, Dengke Wang, Fengli Yang, Jia Ye, Harald Haas, [arXiv:2612.05110](https://arxiv.org/abs/2612.05110)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7d05f988f3cd7168`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ow_isac_surv.py`](src/verify_ow_isac_surv.py), [`lean/OwIsacSurv.lean`](lean/OwIsacSurv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chen Chen, Yungui Nie, Tiantian Chu, Zuzheng Wang, Zhihong Zeng, Dengke Wang, Fengli Yang, Jia Ye, Harald Haas ([arXiv:2612.05110](https://arxiv.org/abs/2612.05110), *A Survey on Optical Wireless Integrated Sensing and Communication*) study A Survey on Optical Wireless Integrated Sensing and Communication.

## Our Verified Contribution

1. **Universal Optical-Power Resource Partition proving communication optical power `pCom <= pTot` and co-designed sensing power `pTot - pCom` conserve total eye-safe transmit budget `pCom + (pTot - pCom) = pTot`, reducing to communication-only mode iff `pCom = pTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Optical Wireless ISAC Joint Communication-Sensing Power-Split Conservation) (Python `0/0/0`, `7d05f988f3cd7168`):** exact-Q/integer verification.
