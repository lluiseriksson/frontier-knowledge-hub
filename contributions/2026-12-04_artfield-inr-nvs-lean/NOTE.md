# ArtField: Novel View Synthesis with Articulated Motion via Implicit Neural Representations: Constructive Lean 4 Universal Articulated-Scene Part Conservation proving partitioning an articulated object into `pStat` base components and `pArt >= 1` articulated links (`pStat + pArt = pTot`) enforces `pStat < pTot ∧ pTot - pStat = pArt`

- **Original Paper:** Lian Fu, Shuxiang Xie, Itsuki Hirako, Lun Miao, Takeshi Oishi, [arXiv:2612.05011](https://arxiv.org/abs/2612.05011)
- **Date (UTC):** 2026-12-04T18:59:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`828e3913b3ba03ef`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_artfield_inr_nvs.py`](src/verify_artfield_inr_nvs.py), [`lean/ArtfieldInrNvs.lean`](lean/ArtfieldInrNvs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lian Fu, Shuxiang Xie, Itsuki Hirako, Lun Miao, Takeshi Oishi ([arXiv:2612.05011](https://arxiv.org/abs/2612.05011), *ArtField: Novel View Synthesis with Articulated Motion via Implicit Neural Representations*) study ArtField: Novel View Synthesis with Articulated Motion via Implicit Neural Representations.

## Our Verified Contribution

1. **Universal Articulated-Scene Part Conservation proving partitioning an articulated object into `pStat` base components and `pArt >= 1` articulated links (`pStat + pArt = pTot`) enforces `pStat < pTot ∧ pTot - pStat = pArt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ArtField Articulated Neural-Field Static-vs-Mobile Part Conservation) (Python `0/0/0`, `828e3913b3ba03ef`):** exact-Q/integer verification.
