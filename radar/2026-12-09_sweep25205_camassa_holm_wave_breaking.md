# Sweep #25205 — A Complete Characterization of Wave Breaking for the Camassa--Holm Equation (`arXiv:2612.09972`, Cycle #2749)

- **Date:** 2026-12-09
- **Paper:** *A Complete Characterization of Wave Breaking for the Camassa--Holm Equation*, `arXiv:2612.09972` (`Analysis of PDEs, Camassa-Holm Wave Breaking (math.AP)`)
- **Contribution:** [#22769 — `contributions/2026-12-09_camassa_holm_wave_breaking/NOTE.md`](../contributions/2026-12-09_camassa_holm_wave_breaking/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25110` | **Verifier SHA-256:** `9a1993bd951a442cbf74f270a4b354f5a35c8d6d1f0d32f8d805602804d0bf61`
- **Verification:** **CLEAN PASS** — `python -W error verify_camassa_holm_breaking.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CamassaHolmWaveBreaking.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3 peakon Sobolev equality profiles, 3 point-breaking windows, and nonlocal pressure sources ['17/2','33/4','25/8']
- Formalized 20 Init-only Lean 4.36.0 theorems including chWindow_product_identity, point_break_product_neg, and peakon_h1_sharp_equality (ALL_ZERO_BAD)
