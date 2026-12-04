# Sweep #3263 — MLP Cache: A Post-Hoc Memory-Compute Trade-off for Transformer Inference: Constructive Lean 4 Universal cache-reuse compute savings proving serving `1 <= nHit` recurring tokens via compact local cache predictors (`cCache < cMlp`) strictly lowers total inference compute vs full MLP evaluation (`nHit * cCache + nMiss * cMlp < (nHit + nMiss) * cMlp`) (`arXiv:2612.02874`)

- **Date (UTC):** 2026-12-04T04:51:32Z
- **Original author(s):** Huzheng Yang, Yiqiao Huang, Qingqiao Hu, Dongdi Zhao, Jiaxing Zhang, Di Fu ([arXiv:2612.02874](https://arxiv.org/abs/2612.02874))
- **Contribution:** `contributions/2026-12-03_mlpcache-tx-lean` (#3172)
- **Verification:** Python `0/0/0` (`4e39cb813ad6db72`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal cache-reuse compute savings proving serving `1 <= nHit` recurring tokens via compact local cache predictors (`cCache < cMlp`) strictly lowers total inference compute vs full MLP evaluation (`nHit * cCache + nMiss * cMlp < (nHit + nMiss) * cMlp`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MLP-Cache Post-Hoc Transformer Inference Compute-Reuse Dominance) (`0/0/0`):** exact arithmetic audit (`4e39cb813ad6db72`).
