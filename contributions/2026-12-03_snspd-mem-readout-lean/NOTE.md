# A Memory-Configurable Readout Architecture for High-Count-Rate Superconducting Nanowire Single-Photon Detectors: Constructive Lean 4 Universal multi-channel detector throughput dominance proving multiplexing `2 <= C` memory-configurable channels of positive count rate `1 <= r` strictly exceeds single-channel dead-time throughput (`r < C * r`)

- **Original Paper:** Dianpeng Wang, Jiamin Xiong, Jia Huang, Hao Liu, Haoji Wang, Hongxin Xu, [arXiv:2612.01104](https://arxiv.org/abs/2612.01104)
- **Date (UTC):** 2026-12-04T07:17:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1bf710b82176a78a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_snspd_mem_readout.py`](src/verify_snspd_mem_readout.py), [`lean/SnspdMemReadout.lean`](lean/SnspdMemReadout.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dianpeng Wang, Jiamin Xiong, Jia Huang, Hao Liu, Haoji Wang, Hongxin Xu ([arXiv:2612.01104](https://arxiv.org/abs/2612.01104), *A Memory-Configurable Readout Architecture for High-Count-Rate Superconducting Nanowire Single-Photon Detectors*) study A Memory-Configurable Readout Architecture for High-Count-Rate Superconducting Nanowire Single-Photon Detectors.

## Our Verified Contribution

1. **Universal multi-channel detector throughput dominance proving multiplexing `2 <= C` memory-configurable channels of positive count rate `1 <= r` strictly exceeds single-channel dead-time throughput (`r < C * r`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Memory-Configurable Multi-Channel SNSPD Throughput-Scaling Law) (Python `0/0/0`, `1bf710b82176a78a`):** exact-Q/integer verification.
