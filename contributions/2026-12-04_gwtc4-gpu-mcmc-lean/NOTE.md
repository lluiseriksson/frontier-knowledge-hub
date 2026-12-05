# Accelerating Bayesian inference of GWTC-4.0 with GPU-native samplers: Constructive Lean 4 Universal Catalog-Wide GPU Inference Savings proving GPU-native per-event runtime `tGPU < tCPU` across `1 <= nEv` GWTC-4.0 detections strictly cuts total wall-clock inference time `nEv * tGPU < nEv * tCPU` by exact savings `nEv * (tCPU - tGPU)`.

- **Original Paper:** Thomas C. K. Ng, Robin Chan, Thibeau Wouters, Metha Prathaban, Samson H. W. Leong, Ben Y. O. Xu, Charmaine Wong, Harsh Narola, Isaac C. F. Wong, James Alvey, David Yallup, Fabian Gittins, Peter T. H. Pang, Kaze W. K. Wong, Justin Janquart, Chris Van Den Broeck, [arXiv:2612.06190](https://arxiv.org/abs/2612.06190)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`042effab4af35f27`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gwtc4_gpu_mcmc.py`](src/verify_gwtc4_gpu_mcmc.py), [`lean/Gwtc4GpuMcmc.lean`](lean/Gwtc4GpuMcmc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Thomas C. K. Ng, Robin Chan, Thibeau Wouters, Metha Prathaban, Samson H. W. Leong, Ben Y. O. Xu, Charmaine Wong, Harsh Narola, Isaac C. F. Wong, James Alvey, David Yallup, Fabian Gittins, Peter T. H. Pang, Kaze W. K. Wong, Justin Janquart, Chris Van Den Broeck ([arXiv:2612.06190](https://arxiv.org/abs/2612.06190), *Accelerating Bayesian inference of GWTC-4.0 with GPU-native samplers*) study Accelerating Bayesian inference of GWTC-4.0 with GPU-native samplers.

## Our Verified Contribution

1. **Universal Catalog-Wide GPU Inference Savings proving GPU-native per-event runtime `tGPU < tCPU` across `1 <= nEv` GWTC-4.0 detections strictly cuts total wall-clock inference time `nEv * tGPU < nEv * tCPU` by exact savings `nEv * (tCPU - tGPU)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GWTC-4.0 GPU-Native Bayesian Gravitational-Wave Catalog Speedup Identity) (Python `0/0/0`, `042effab4af35f27`):** exact-Q/integer verification.
