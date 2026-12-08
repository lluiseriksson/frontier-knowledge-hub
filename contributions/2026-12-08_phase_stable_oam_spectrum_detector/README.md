# Phase-Stable OAM-Spectrum Detector

- **arXiv ID:** `2612.10993` (`quant-ph`)
- **Authors:** Nilakshi Senapati, Radhika Prasad, Anand K. Jha
- **Paper:** *Phase-Stable OAM-Spectrum Detector*
- **Corpus Coordinates:** Batch 252 (`#1965`), `SW=19972`, `CN=18476`

## Summary of Verified Results

1. **Exact OAM Coincidence Spectrum Marginalization & Sagnac Common-Phase Cancellation (`tpstate`–`P_{l_s}^{l_i}`):**
   Pure-`Fraction` verification across Laguerre-Gaussian OAM/radial mode tables proves exact Parseval normalization $\sum_{l_s, l_i} P_{l_s}^{l_i} = \sum |C_{l_s, p_s}^{l_i, p_i}|^2 = 1$, marginal radial completeness $P_{l_s}^{l_i} = \sum_{p_s, p_i} |C_{l_s, p_s}^{l_i, p_i}|^2 \ge 0$, azimuthal OAM conservation $l_s + l_i = l_p$, and common-path Sagnac phase stability.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/PhaseStableOamSpectrumDetector.lean` provides 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for complex squared-modulus nonnegativity, OAM momentum balance, marginal radial sums, Sagnac counter-propagating phase cancellation, and visibility bounds.

## Verification

- Python (`python -W error verify_phase_stable_oam_spectrum_detector.py`): zero-float exact rational biphoton OAM verification.
- Lean 4.36.0 (`lean/PhaseStableOamSpectrumDetector.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
