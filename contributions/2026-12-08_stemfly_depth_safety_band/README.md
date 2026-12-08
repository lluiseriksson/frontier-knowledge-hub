# Cycle #2098 — STEMFly Obstacle Depth Clearance Ratio & UAV Altitude Deadband (`arXiv:2612.11683`)

- **Paper:** Guangdao Zhu, Xu Chen, Shuhong Hou, Weili Guan, Bin Chen, Yaowei Wang, Xiang Deng, *STEMFly: Enhancing UAV Vision-Language Navigation via Sensor Grounding, Temporal Diversity and Episodic Memory*, [`arXiv:2612.11683`](https://arxiv.org/abs/2612.11683) (`cs.RO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_stemfly_depth_safety_band.py`](./verify_stemfly_depth_safety_band.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/StemflyDepthSafetyBand.lean`](./lean/StemflyDepthSafetyBand.lean)

## Verified Core Results
1. **Pixel Depth Clearance Mask & Fraction (`neurips_2026.tex`):** Exact rational checks on `M_c(u, v) = 1[D_c(u, v) <= tau_dist]` and obstacle coverage fraction `R_c = (1/(H W)) sum M_c in [0, 1]`, monotonic wrt `tau_dist`.
2. **IMU Altitude Partition Band (`neurips_2026.tex`):** Exact trichotomy partitioning `h_t` into ascend (`h_t < H_min`), safe deadband (`H_min <= h_t <= H_max`, empty guidance), and descend (`h_t > H_max`) whenever `H_min <= H_max`.
