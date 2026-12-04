# CAMP: Selection-Free Test-Time Out-of-Distribution Detection with Vision-Language Models: Constructive Lean 4 Universal ID-vs-OOD Score Margin proving any out-of-distribution score `sOod <= tau` and in-distribution score `tau < sId` satisfy strict separability `sOod < sId` with additive gap `(tau - sOod) + (sId - tau) = sId - sOod`

- **Original Paper:** Hyunwoo Park, Saerin Lim, Seoung Bum Kim, [arXiv:2612.06022](https://arxiv.org/abs/2612.06022)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4f09cdbf911205cf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_camp_tt_ood.py`](src/verify_camp_tt_ood.py), [`lean/CampTtOod.lean`](lean/CampTtOod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hyunwoo Park, Saerin Lim, Seoung Bum Kim ([arXiv:2612.06022](https://arxiv.org/abs/2612.06022), *CAMP: Selection-Free Test-Time Out-of-Distribution Detection with Vision-Language Models*) study CAMP: Selection-Free Test-Time Out-of-Distribution Detection with Vision-Language Models.

## Our Verified Contribution

1. **Universal ID-vs-OOD Score Margin proving any out-of-distribution score `sOod <= tau` and in-distribution score `tau < sId` satisfy strict separability `sOod < sId` with additive gap `(tau - sOod) + (sId - tau) = sId - sOod` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CAMP Selection-Free Test-Time OOD Detection Margin Separation) (Python `0/0/0`, `4f09cdbf911205cf`):** exact-Q/integer verification.
