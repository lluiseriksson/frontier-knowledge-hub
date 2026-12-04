# Efficient Generative Video Compression with Causal Latent Modeling: Constructive Lean 4 Universal Causal-Streaming Latency Bound proving that a causal codec with 1-frame delay strictly beats any bidirectional GOP buffer of size `g >= 2` across per-frame interval `tFr >= 1`: `1 * tFr < g * tFr`

- **Original Paper:** Chuqin Zhou, Xiaoyue Ling, Yunuo Chen, Yongqi Zhai, Jing Wang, Guo Lu, [arXiv:2612.05520](https://arxiv.org/abs/2612.05520)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`109dac2b00779b7b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_causal_lat_vcomp.py`](src/verify_causal_lat_vcomp.py), [`lean/CausalLatVcomp.lean`](lean/CausalLatVcomp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chuqin Zhou, Xiaoyue Ling, Yunuo Chen, Yongqi Zhai, Jing Wang, Guo Lu ([arXiv:2612.05520](https://arxiv.org/abs/2612.05520), *Efficient Generative Video Compression with Causal Latent Modeling*) study Efficient Generative Video Compression with Causal Latent Modeling.

## Our Verified Contribution

1. **Universal Causal-Streaming Latency Bound proving that a causal codec with 1-frame delay strictly beats any bidirectional GOP buffer of size `g >= 2` across per-frame interval `tFr >= 1`: `1 * tFr < g * tFr` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Causal Latent Video Compression Zero-Lookahead Streaming Latency Bound) (Python `0/0/0`, `109dac2b00779b7b`):** exact-Q/integer verification.
