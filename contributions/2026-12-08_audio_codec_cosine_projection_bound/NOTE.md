# Adversarial Vulnerabilities of Neural Audio Codecs in Waveform Reconstruction and Downstream Tasks (`arXiv:2612.11193`)

- **Cycle:** `#2243` | **Contrib:** `#18909` | **Sweep:** `#20695`
- **Opportunity ID:** `OPP-2026-12-08-20725`
- **Domain:** `Adversarial Neural Audio Codecs & STFT Metrics (cs.SD, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_audio_codec_cosine_projection_bound.py`](./verify_audio_codec_cosine_projection_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=364569fc4b28862672502d2f91dc070cc92032be17f638a73d95bfd8ff296822`
- **Lean 4.36.0 Module:** [`lean/AudioCodecCosineProjectionBound.lean`](./lean/AudioCodecCosineProjectionBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies L_inf PGD box projection clamping in [-eps, eps], odd reflection symmetry, STFT reconstruction residual shift invariance, and Cauchy-Schwarz cosine slack.

- Verified 3 exact-Q PGD clamping + STFT + speaker-embedding Cauchy-Schwarz cases with zero slack violation
- Formalized 20 Init-only Lean 4.36.0 theorems including boxClamp_odd, boxClamp_mono_x, and stftDiffSq_scale (ALL_ZERO_BAD)
