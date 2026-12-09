# PhoST-Field: Self-Supervised Continuous 4D Fluorescence Denoising under Nonstationary Photon Statistics (`arXiv:2612.10805`)

- **Cycle:** `#2414` | **Contrib:** `#20540` | **Sweep:** `#22646`
- **Opportunity ID:** `OPP-2026-12-09-22236`
- **Domain:** `4D Fluorescence Photon Denoising & Attenuation Envelopes (eess.IV)`
- **Python Verifier (`-W error`):** [`verify_phost_attenuation_envelope.py`](./verify_phost_attenuation_envelope.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a1b6555576060bffb8c4e83d5d7b8962c590b307d7a45624af5fe67ed3610c7a`
- **Lean 4.36.0 Module:** [`lean/PhostAttenuationEnvelope.lean`](./lean/PhostAttenuationEnvelope.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies separable depth-attenuation & bleaching rate envelope 0 <= A*B*F <= F and nonstationary Poisson slice ordering.

- Verified 3 exact-Q separable attenuation-bleaching contraction, Poisson mean-variance identity, and slice timestamp ordering checks
- Formalized 20 Init-only Lean 4.36.0 theorems including effField_le_fluor, effField_mono_a, and attenDefect_anti_atten (ALL_ZERO_BAD)
