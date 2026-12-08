# Cycle #2124 — Fermi Polaron Spectroscopy Saturation Correction Bounds (`arXiv:2612.11477`)

- **Paper:** Tobias Krom, Michael Rautenberg, Eugen Dizer, Olivier Bleu, Eleonora Lippi, Tilman Enss, Richard Schmidt, Manfred Salmhofer, Lauriane Chomaz, Matthias Weidemüller, *The heavy Fermi polaron II: injection and ejection spectroscopy*, [`arXiv:2612.11477`](https://arxiv.org/abs/2612.11477) (`cond-mat.quant-gas`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_fermi_polaron_saturation_correction.py`](./verify_fermi_polaron_saturation_correction.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/FermiPolaronSaturationCorrection.lean`](./lean/FermiPolaronSaturationCorrection.lean)

## Verified Core Results
1. **Saturation-Corrected Absorption Transfer (`eq:cor_fct`):** Exact rational checks on cleared-denominator saturation equation $\alpha_{\mathrm{cor}}^{C_1} (1 - (\alpha / C_0)^{C_1}) = \alpha^{C_1}$, proving $\alpha_{\mathrm{cor}} \ge \alpha \ge 0$ and convexity / monotone amplification for $0 \le \alpha < C_0$.
2. **Spectroscopic Transfer Weight Conservation (`eq:spec_fct`):** Exact rational proportionalities $I(\hbar\omega) E_F \propto \alpha_{\mathrm{cor}} / (\pi \xi \Omega_0^2 \tau) \ge 0$.
