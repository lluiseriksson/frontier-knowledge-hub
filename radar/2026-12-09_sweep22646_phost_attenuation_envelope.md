# Sweep #22646 — PhoST-Field: Self-Supervised Continuous 4D Fluorescence Denoising under Nonstationary Photon Statistics (`arXiv:2612.10805`, Cycle #2414)

- **Date:** 2026-12-09
- **Paper:** *PhoST-Field: Self-Supervised Continuous 4D Fluorescence Denoising under Nonstationary Photon Statistics*, `arXiv:2612.10805` (`4D Fluorescence Photon Denoising & Attenuation Envelopes (eess.IV)`)
- **Contribution:** [#20540 — `contributions/2026-12-09_phost_attenuation_envelope/NOTE.md`](../contributions/2026-12-09_phost_attenuation_envelope/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22236` | **Verifier SHA-256:** `a1b6555576060bffb8c4e83d5d7b8962c590b307d7a45624af5fe67ed3610c7a`
- **Verification:** **CLEAN PASS** — `python -W error verify_phost_attenuation_envelope.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PhostAttenuationEnvelope.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q separable attenuation-bleaching contraction, Poisson mean-variance identity, and slice timestamp ordering checks
- Formalized 20 Init-only Lean 4.36.0 theorems including effField_le_fluor, effField_mono_a, and attenDefect_anti_atten (ALL_ZERO_BAD)
