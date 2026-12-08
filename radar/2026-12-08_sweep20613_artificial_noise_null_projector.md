# Sweep #20613 — Predictive-Covariance Artificial Noise for Near-Field Physical-Layer Security under Tracking Uncertainty (`arXiv:2612.11376`, Cycle #2161)

- **Date:** 2026-12-08
- **Paper:** *Predictive-Covariance Artificial Noise for Near-Field Physical-Layer Security under Tracking Uncertainty*, `arXiv:2612.11376` (`Near-Field Secrecy & Artificial-Noise Projection (eess.SP)`)
- **Contribution:** [#18827 — `contributions/2026-12-08_artificial_noise_null_projector/NOTE.md`](../contributions/2026-12-08_artificial_noise_null_projector/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20643` | **Verifier SHA-256:** `b97c3c8d663873315288e55dea2d74aa154450a2102946365668e1909bcbd1c8`
- **Verification:** **CLEAN PASS** — `python -W error verify_artificial_noise_null_projector.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ArtificialNoiseNullProjector.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q projection matrices and predictive artificial-noise covariances confirming zero leakage to legitimate channel h_b
- Formalized 20 Init-only Lean 4.36.0 theorems including projBob2_null, pPerp2_idemp_entry11, and pPerp2_idemp_offdiag (ALL_ZERO_BAD)
