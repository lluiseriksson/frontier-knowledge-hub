# Constant-Modulus Phase-Quantized MUSIC for Direction-of-Arrival Estimation (`arXiv:2612.09644`)

- **Cycle:** `#2872` | **Contrib:** `#23637` | **Sweep:** `#26218`
- **Opportunity ID:** `OPP-2026-12-10-26123`
- **Domain:** `Array Signal Processing, Constant-Modulus Phase-Quantized MUSIC (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_phase_quantized_music.py`](./verify_phase_quantized_music.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=19b43919ce41b3bcc73b7e8dcfde4e99ebf10cf1198a67f8ff4d713155263301`
- **Lean 4.36.0 Module:** [`PhaseQuantizedMUSIC.lean`](./PhaseQuantizedMUSIC.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rotated QPSK constant-modulus invariance, Gaussian-integer norm multiplicativity, Hermitian PSD sample covariance Tr(R_z)=6, and U_n^H a(theta)=0 DoA nulling.

- Verified 3 exact Q[i] suites covering Q=4 constant modulus, exact sample covariance Hermiticity and v^H R_z v >= 0, and broadside/endfire noise-subspace orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems including gaussian_norm_multiplicative, qpsk_const_modulus_rotation, and sample_covariance_hermitian_diag_real (ALL_ZERO_BAD)
