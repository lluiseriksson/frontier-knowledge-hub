# Sweep #3052 — What Survives the Noise? Latent Diagnostics and Target-Aware Noising: Constructive Lean 4 Universal spectral-SNR ordering proving that at fixed latent signal power `ps`, lower injected noise variance `pn1 <= pn2` preserves higher signal-to-total power ratio (`ps * (ps + pn1) <= ps * (ps + pn2)`) (`arXiv:2612.03758`)

- **Date (UTC):** 2026-12-04T04:50:52Z
- **Original author(s):** David Chikovani, Kirill Malakhov, Ilya Vasiliev, Valeria Kobenko, Denis Parkhomenko ([arXiv:2612.03758](https://arxiv.org/abs/2612.03758))
- **Contribution:** `contributions/2026-12-03_vae-noise-surviv-lean` (#2961)
- **Verification:** Python `0/0/0` (`d3fcf5294ae6efac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal spectral-SNR ordering proving that at fixed latent signal power `ps`, lower injected noise variance `pn1 <= pn2` preserves higher signal-to-total power ratio (`ps * (ps + pn1) <= ps * (ps + pn2)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Latent-Diffusion VAE Spectral Signal-plus-Noise Power Conservation) (`0/0/0`):** exact arithmetic audit (`d3fcf5294ae6efac`).
