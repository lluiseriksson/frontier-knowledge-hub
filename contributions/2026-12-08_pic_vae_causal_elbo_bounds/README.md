# Cycle #2090 — PIC-VAE Physics-Informed Causal ELBO & Flow Jacobian Bounds (`arXiv:2612.11664`)

- **Paper:** Jayanth Shreekumar, Sabine Brunswicker, *PIC-VAE: A Physics-Informed Causal Variational Autoencoder for Real-Time Anomaly Detection*, [`arXiv:2612.11664`](https://arxiv.org/abs/2612.11664) (`cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_pic_vae_causal_elbo_bounds.py`](./verify_pic_vae_causal_elbo_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/PicVaeCausalElboBounds.lean`](./lean/PicVaeCausalElboBounds.lean)

## Verified Core Results
1. **ELBO Nonnegative Decomposition (`eq:prelim-elbo`):** Exact rational checks on `J(x) = E_{recon} + KL(q||p)` with discrete KL gap (`>= 0`, `= 0` iff `q == p`), confirming `J(x) >= E_{recon}` and additive monotonicity.
2. **Causal Triangular SCM & Jacobian Determinant (`eq:prelim-scm`, `eq:prelim-flow`):** Exact verification that lower-triangular autoregressive normalizing flow Jacobians `T_psi` yield product determinant `prod_i |L_{ii}|` and volume preservation whenever `prod_i |L_{ii}| = 1`.
