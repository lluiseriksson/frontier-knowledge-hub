# Cycle #2057 — SamePath Exact Radix-256 Ozaki Limb Multiplication & Deterministic Fixed-Point Sum (`arXiv:2612.11575`)

- **Paper:** Yifei Wang, Jianxing Qin, Hancheng Ye, Qinsi Wang, Tingjun Chen, Hai ``Helen'' Li, Danyang Zhuo, Yiran Chen, *SamePath: Full-Stack Deterministic LLM Inference Across GPU Generations and Vendors*, [`arXiv:2612.11575`](https://arxiv.org/abs/2612.11575) (`cs.DC`, `cs.OS`).
- **Verification scripts:**
  - Zero-float exact integer verifier: [`verify_samepath_deterministic_fixedpoint_radix.py`](./verify_samepath_deterministic_fixedpoint_radix.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SamepathDeterministicFixedpointRadix.lean`](./lean/SamepathDeterministicFixedpointRadix.lean)

## Verified Core Results
1. **3-Limb Radix-256 Ozaki Decomposition Identity (`eq:bal8`):** Exact verification that splitting $x = 2^{16} x_h + 2^8 x_m + x_\ell$ and $y = 2^{16} y_h + 2^8 y_m + y_\ell$ satisfies
   $$x \cdot y = 2^{32} t_{hh} + 2^{24}(t_{hm} + t_{mh}) + 2^{16}(t_{h\ell} + t_{mm} + t_{\ell h}) + 2^8(t_{m\ell} + t_{\ell m}) + t_{\ell\ell},$$
   with each partial product $t_{ab} = x_a y_b$ exact within integer accumulators across heterogeneous GPUs.
2. **Permutation-Invariant Fixed-Point Superaccumulator (`eq:xv-sum`):** Exact check that integer fixed-point accumulation $\sum_i \mathrm{trunc}(x_i 2^k)$ is strictly associative and permutation-invariant across arbitrary parallel thread reduction orderings.
