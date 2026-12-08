# Predictive-Covariance Artificial Noise for Near-Field Physical-Layer Security under Tracking Uncertainty (`arXiv:2612.11376`)

- **Cycle:** `#2161` | **Contrib:** `#18827` | **Sweep:** `#20613`
- **Opportunity ID:** `OPP-2026-12-08-20643`
- **Domain:** `Near-Field Secrecy & Artificial-Noise Projection (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_artificial_noise_null_projector.py`](./verify_artificial_noise_null_projector.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b97c3c8d663873315288e55dea2d74aa154450a2102946365668e1909bcbd1c8`
- **Lean 4.36.0 Module:** [`lean/ArtificialNoiseNullProjector.lean`](./lean/ArtificialNoiseNullProjector.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Bob orthogonal AN null projector P_perp^2 = P_perp, P_perp h_b = 0, and unit-trace covariance normalization tr(Q) = 1.

- Verified 3 exact-Q projection matrices and predictive artificial-noise covariances confirming zero leakage to legitimate channel h_b
- Formalized 20 Init-only Lean 4.36.0 theorems including projBob2_null, pPerp2_idemp_entry11, and pPerp2_idemp_offdiag (ALL_ZERO_BAD)
