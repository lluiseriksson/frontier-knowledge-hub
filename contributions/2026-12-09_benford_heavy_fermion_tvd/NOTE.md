# First-digit statistics reveal data-curation fingerprints in a heavy-fermion database (`arXiv:2612.09985`)

- **Cycle:** `#2745` | **Contrib:** `#22765` | **Sweep:** `#25201`
- **Opportunity ID:** `OPP-2026-12-09-25106`
- **Domain:** `Condensed Matter & Statistical Curation, Benford TVD Diagnostics (cond-mat.str-el)`
- **Python Verifier (`-W error`):** [`verify_benford_heavy_fermion.py`](./verify_benford_heavy_fermion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=286b213d75d46c469a16df8d484c4c041abe2514d92e60b1cef238d00f23ff36`
- **Lean 4.36.0 Module:** [`lean/BenfordHeavyFermionTVD.lean`](./lean/BenfordHeavyFermionTVD.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Benford normalization prod_{d=1}^9 (1+1/d) = 10, TVD simplex triangle bound (1/50 <= 3/100), and quantization error <= delta/2 (1/20).

- Verified 3 exact-Q suites over Benford telescoping product (10), discrete simplex TVD triangle inequality, and decimal-shift quantization bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including tvd3Cleared_triangle, tvd_diff_le_triangle, and benford_telescope_prod_2_to_10 (ALL_ZERO_BAD)
