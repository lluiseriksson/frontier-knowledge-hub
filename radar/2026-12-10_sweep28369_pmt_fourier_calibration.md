# Sweep #28369 — A new approach to photomultiplier tube calibration using Fourier analysis (`arXiv:2612.08672`, Cycle #3243)

- **Date:** 2026-12-10
- **Paper:** *A new approach to photomultiplier tube calibration using Fourier analysis*, `arXiv:2612.08672` (`High Energy Physics - Experiment (hep-ex)`)
- **Contribution:** [#25498 — `contributions/2026-12-10_pmt_fourier_calibration/NOTE.md`](../contributions/2026-12-10_pmt_fourier_calibration/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28274` | **Verifier SHA-256:** `a77962b4163663b8c7e95d2d2f644adfcf27719620b77afa87f215be3ee4b7d5`
- **Verification:** **CLEAN PASS** — `python -W error verify_pmt_fourier_calibration.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PmtFourierCalibration.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Fourier PMT calibration suites confirming unbiased gain recovery G=12, characteristic modulus damping <= -1/2, and Poisson weight recurrence w_2 = 9/8
- Formalized 20 Init-only Lean 4.36.0 theorems including gain_estimation_exact, fourier_damping_exponent_nonpos, and single_pe_shape_weight_sum (ALL_ZERO_BAD)
