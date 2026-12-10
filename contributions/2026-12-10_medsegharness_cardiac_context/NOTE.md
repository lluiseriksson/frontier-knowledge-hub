# MedSegHarness: A Harness for Direct and Interactive Cardiac Segmentation with Slice and Phase Context (`arXiv:2612.09594`)

- **Cycle:** `#2890` | **Contrib:** `#23655` | **Sweep:** `#26236`
- **Opportunity ID:** `OPP-2026-12-10-26141`
- **Domain:** `Computer Vision & Medical Image Analysis (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_medseg_harness.py`](./verify_medseg_harness.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6cc8251617b54e6fdc2ec3c07964e92c93d8e6676251ee50ebb0914d58f52166`
- **Lean 4.36.0 Module:** [`MedSegHarnessContext.lean`](./MedSegHarnessContext.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies slice-phase neighborhood topology C_*, exact affine viewport-to-native pixel mapping invertibility & center conservation, Dice-Jaccard bijection J = D/(2 - D), and error decomposition.

- Verified 3 exact-Q suites covering slice-phase neighbor symmetries across Z=1..8, affine coordinate round-trips, and Dice-Jaccard inequalities J <= D <= 2*J
- Formalized 20 Init-only Lean 4.36.0 theorems including dice_ge_jacc_cross, affine_center_cleared_denom, and quality_decomposition_identity (ALL_ZERO_BAD)
