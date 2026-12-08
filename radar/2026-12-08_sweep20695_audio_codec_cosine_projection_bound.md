# Sweep #20695 — Adversarial Vulnerabilities of Neural Audio Codecs in Waveform Reconstruction and Downstream Tasks (`arXiv:2612.11193`, Cycle #2243)

- **Date:** 2026-12-08
- **Paper:** *Adversarial Vulnerabilities of Neural Audio Codecs in Waveform Reconstruction and Downstream Tasks*, `arXiv:2612.11193` (`Adversarial Neural Audio Codecs & STFT Metrics (cs.SD, cs.LG)`)
- **Contribution:** [#18909 — `contributions/2026-12-08_audio_codec_cosine_projection_bound/NOTE.md`](../contributions/2026-12-08_audio_codec_cosine_projection_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20725` | **Verifier SHA-256:** `364569fc4b28862672502d2f91dc070cc92032be17f638a73d95bfd8ff296822`
- **Verification:** **CLEAN PASS** — `python -W error verify_audio_codec_cosine_projection_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AudioCodecCosineProjectionBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q PGD clamping + STFT + speaker-embedding Cauchy-Schwarz cases with zero slack violation
- Formalized 20 Init-only Lean 4.36.0 theorems including boxClamp_odd, boxClamp_mono_x, and stftDiffSq_scale (ALL_ZERO_BAD)
