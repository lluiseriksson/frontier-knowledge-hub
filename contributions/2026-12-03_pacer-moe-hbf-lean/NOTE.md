# PACER: Accelerating Mixture-of-Experts LLM Inference on High Bandwidth Flash Memory via Resource-Aware Expert Prefetching and Caching: Constructive Lean 4 Universal MoE top-`K` sparse weight-traffic theorem (`0 < K < E`, expert size `W > 0`)

- **Original Paper:** Geraldo F. Oliveira, Ahmet Caner Yüzügüler, Renzo Andri, Arash Tavakkol, Mohammad Sadrosadati, Onur Mutlu, [arXiv:2612.02987](https://arxiv.org/abs/2612.02987)
- **Date (UTC):** 2026-12-03T22:41:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cae88589431ddbc3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pacer_moe_hbf.py`](src/verify_pacer_moe_hbf.py), [`lean/PacerMoeHbf.lean`](lean/PacerMoeHbf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Geraldo F. Oliveira, Ahmet Caner Yüzügüler, Renzo Andri, Arash Tavakkol, Mohammad Sadrosadati, Onur Mutlu ([arXiv:2612.02987](https://arxiv.org/abs/2612.02987), *PACER: Accelerating Mixture-of-Experts LLM Inference on High Bandwidth Flash Memory via Resource-Aware Expert Prefetching and Caching*) study PACER: Accelerating Mixture-of-Experts LLM Inference on High Bandwidth Flash Memory via Resource-Aware Expert Prefetching and Caching.

## Our Verified Contribution

1. **Universal MoE top-`K` sparse weight-traffic theorem (`0 < K < E`, expert size `W > 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`PACER` Mixture-of-Experts on High-Bandwidth Flash: Sparse Expert Bandwidth Bound) (Python `0/0/0`, `cae88589431ddbc3`):** exact-Q/integer verification.
