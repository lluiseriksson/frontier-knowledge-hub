# Sweep #5624 — CAMP: Selection-Free Test-Time Out-of-Distribution Detection with Vision-Language Models: Constructive Lean 4 Universal ID-vs-OOD Score Margin proving any out-of-distribution score `sOod <= tau` and in-distribution score `tau < sId` satisfy strict separability `sOod < sId` with additive gap `(tau - sOod) + (sId - tau) = sId - sOod` (`arXiv:2612.06022`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Hyunwoo Park, Saerin Lim, Seoung Bum Kim ([arXiv:2612.06022](https://arxiv.org/abs/2612.06022))
- **Contribution:** `contributions/2026-12-04_camp-tt-ood-lean` (#5460)
- **Verification:** Python `0/0/0` (`4f09cdbf911205cf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal ID-vs-OOD Score Margin proving any out-of-distribution score `sOod <= tau` and in-distribution score `tau < sId` satisfy strict separability `sOod < sId` with additive gap `(tau - sOod) + (sId - tau) = sId - sOod` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CAMP Selection-Free Test-Time OOD Detection Margin Separation) (`0/0/0`):** exact arithmetic audit (`4f09cdbf911205cf`).
