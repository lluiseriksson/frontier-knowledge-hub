# A new approach to photomultiplier tube calibration using Fourier analysis (`arXiv:2612.08672`)

- **Cycle:** `#3243` | **Contrib:** `#25498` | **Sweep:** `#28369`
- **Opportunity ID:** `OPP-2026-12-10-28274`
- **Domain:** `High Energy Physics - Experiment (hep-ex)`
- **Python Verifier (`-W error`):** [`verify_pmt_fourier_calibration.py`](./verify_pmt_fourier_calibration.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a77962b4163663b8c7e95d2d2f644adfcf27719620b77afa87f215be3ee4b7d5`
- **Lean 4.36.0 Module:** [`PmtFourierCalibration.lean`](./PmtFourierCalibration.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies PMT gain extraction G = (Q_R - Q_0)/mu and relative bias Delta G = 1/60 (eq:gain, eq:bias), Fourier characteristic damping argument -mu*(1 - Re[tilde S(k)]) - (sigma_0^2/2)*k^2 <= -1/2 < 0 (eq:mag_sr), and exact Poisson weight recurrence n*w_n == mu*w_{n-1} (eq:sr_1).

- Verified 3 exact-Q Fourier PMT calibration suites confirming unbiased gain recovery G=12, characteristic modulus damping <= -1/2, and Poisson weight recurrence w_2 = 9/8
- Formalized 20 Init-only Lean 4.36.0 theorems including gain_estimation_exact, fourier_damping_exponent_nonpos, and single_pe_shape_weight_sum (ALL_ZERO_BAD)
