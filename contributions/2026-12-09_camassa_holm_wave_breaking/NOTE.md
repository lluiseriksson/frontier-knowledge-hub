# A Complete Characterization of Wave Breaking for the Camassa--Holm Equation (`arXiv:2612.09972`)

- **Cycle:** `#2749` | **Contrib:** `#22769` | **Sweep:** `#25205`
- **Opportunity ID:** `OPP-2026-12-09-25110`
- **Domain:** `Analysis of PDEs, Camassa-Holm Wave Breaking (math.AP)`
- **Python Verifier (`-W error`):** [`verify_camassa_holm_breaking.py`](./verify_camassa_holm_breaking.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9a1993bd951a442cbf74f270a4b354f5a35c8d6d1f0d32f8d805602804d0bf61`
- **Lean 4.36.0 Module:** [`lean/CamassaHolmWaveBreaking.lean`](./lean/CamassaHolmWaveBreaking.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sharp peakon H^1 Sobolev constant 1/sqrt(2), refined window A(0)*B(0) = u^2 - u_x^2 < 0, and nonnegative nonlocal pressure source.

- Verified 3 exact-Q suites covering 3 peakon Sobolev equality profiles, 3 point-breaking windows, and nonlocal pressure sources ['17/2','33/4','25/8']
- Formalized 20 Init-only Lean 4.36.0 theorems including chWindow_product_identity, point_break_product_neg, and peakon_h1_sharp_equality (ALL_ZERO_BAD)
