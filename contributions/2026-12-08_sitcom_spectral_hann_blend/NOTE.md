# SitCom: Scaling Egocentric Multi-Party Spoken Dialogue for Situated Communication Assistance (`arXiv:2612.11378`)

- **Cycle:** `#1986` | **Contrib:** `#18497` | **Sweep:** `#19993`
- **Opportunity ID:** `OPP-2026-12-08-20023`
- **Domain:** `Audio-Visual Dialogue & Acoustic Signal Processing (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_sitcom_spectral_hann_blend.py`](./verify_sitcom_spectral_hann_blend.py) — `CHECKS=257`, `OVERALL: ALL PASS`, `CERT_SHA256=87275cdb89024d5a65ec19f220f788aab44a260a17151258b6bc361b30af3f4f`
- **Lean 4.36.0 Module:** [`lean/SitcomSpectralHannBlend.lean`](./lean/SitcomSpectralHannBlend.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Certifies raised-cosine spectral Hann-blend partition of unity W(f) + (1-W(f)) = 1, clipped crossover monotonicity, and affine convexity bounds.

- Verified 257 exact-Q Pythagorean cos^2+sin^2=1 frequency weights, convex transfer envelopes, and crossover clipping trajectories
- Formalized 20 Init-only Lean 4.36.0 theorems including blendScaled_upper_bound, clipSpan_monotone, and blendScaled_midpoint_double (ALL_ZERO_BAD)
