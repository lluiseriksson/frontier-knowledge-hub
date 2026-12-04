# What Survives the Noise? Latent Diagnostics and Target-Aware Noising: Constructive Lean 4 Universal spectral-SNR ordering proving that at fixed latent signal power `ps`, lower injected noise variance `pn1 <= pn2` preserves higher signal-to-total power ratio (`ps * (ps + pn1) <= ps * (ps + pn2)`)

- **Original Paper:** David Chikovani, Kirill Malakhov, Ilya Vasiliev, Valeria Kobenko, Denis Parkhomenko, [arXiv:2612.03758](https://arxiv.org/abs/2612.03758)
- **Date (UTC):** 2026-12-04T04:50:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d3fcf5294ae6efac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vae_noise_surviv.py`](src/verify_vae_noise_surviv.py), [`lean/VaeNoiseSurviv.lean`](lean/VaeNoiseSurviv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

David Chikovani, Kirill Malakhov, Ilya Vasiliev, Valeria Kobenko, Denis Parkhomenko ([arXiv:2612.03758](https://arxiv.org/abs/2612.03758), *What Survives the Noise? Latent Diagnostics and Target-Aware Noising*) study What Survives the Noise? Latent Diagnostics and Target-Aware Noising.

## Our Verified Contribution

1. **Universal spectral-SNR ordering proving that at fixed latent signal power `ps`, lower injected noise variance `pn1 <= pn2` preserves higher signal-to-total power ratio (`ps * (ps + pn1) <= ps * (ps + pn2)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Latent-Diffusion VAE Spectral Signal-plus-Noise Power Conservation) (Python `0/0/0`, `d3fcf5294ae6efac`):** exact-Q/integer verification.
