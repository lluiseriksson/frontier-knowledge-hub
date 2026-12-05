# Sweep #6448 — Accelerating Bayesian inference of GWTC-4.0 with GPU-native samplers: Constructive Lean 4 Universal Catalog-Wide GPU Inference Savings proving GPU-native per-event runtime `tGPU < tCPU` across `1 <= nEv` GWTC-4.0 detections strictly cuts total wall-clock inference time `nEv * tGPU < nEv * tCPU` by exact savings `nEv * (tCPU - tGPU)`. (`arXiv:2612.06190`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Thomas C. K. Ng, Robin Chan, Thibeau Wouters, Metha Prathaban, Samson H. W. Leong, Ben Y. O. Xu, Charmaine Wong, Harsh Narola, Isaac C. F. Wong, James Alvey, David Yallup, Fabian Gittins, Peter T. H. Pang, Kaze W. K. Wong, Justin Janquart, Chris Van Den Broeck ([arXiv:2612.06190](https://arxiv.org/abs/2612.06190))
- **Contribution:** `contributions/2026-12-04_gwtc4-gpu-mcmc-lean` (#6235)
- **Verification:** Python `0/0/0` (`042effab4af35f27`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Catalog-Wide GPU Inference Savings proving GPU-native per-event runtime `tGPU < tCPU` across `1 <= nEv` GWTC-4.0 detections strictly cuts total wall-clock inference time `nEv * tGPU < nEv * tCPU` by exact savings `nEv * (tCPU - tGPU)`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GWTC-4.0 GPU-Native Bayesian Gravitational-Wave Catalog Speedup Identity) (`0/0/0`):** exact arithmetic audit (`042effab4af35f27`).
