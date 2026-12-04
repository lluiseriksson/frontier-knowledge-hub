# MLP Cache: A Post-Hoc Memory-Compute Trade-off for Transformer Inference: Constructive Lean 4 Universal cache-reuse compute savings proving serving `1 <= nHit` recurring tokens via compact local cache predictors (`cCache < cMlp`) strictly lowers total inference compute vs full MLP evaluation (`nHit * cCache + nMiss * cMlp < (nHit + nMiss) * cMlp`)

- **Original Paper:** Huzheng Yang, Yiqiao Huang, Qingqiao Hu, Dongdi Zhao, Jiaxing Zhang, Di Fu, [arXiv:2612.02874](https://arxiv.org/abs/2612.02874)
- **Date (UTC):** 2026-12-04T04:51:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4e39cb813ad6db72`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mlpcache_tx.py`](src/verify_mlpcache_tx.py), [`lean/MlpcacheTx.lean`](lean/MlpcacheTx.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Huzheng Yang, Yiqiao Huang, Qingqiao Hu, Dongdi Zhao, Jiaxing Zhang, Di Fu ([arXiv:2612.02874](https://arxiv.org/abs/2612.02874), *MLP Cache: A Post-Hoc Memory-Compute Trade-off for Transformer Inference*) study MLP Cache: A Post-Hoc Memory-Compute Trade-off for Transformer Inference.

## Our Verified Contribution

1. **Universal cache-reuse compute savings proving serving `1 <= nHit` recurring tokens via compact local cache predictors (`cCache < cMlp`) strictly lowers total inference compute vs full MLP evaluation (`nHit * cCache + nMiss * cMlp < (nHit + nMiss) * cMlp`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MLP-Cache Post-Hoc Transformer Inference Compute-Reuse Dominance) (Python `0/0/0`, `4e39cb813ad6db72`):** exact-Q/integer verification.
