# Sweep #25201 — First-digit statistics reveal data-curation fingerprints in a heavy-fermion database (`arXiv:2612.09985`, Cycle #2745)

- **Date:** 2026-12-09
- **Paper:** *First-digit statistics reveal data-curation fingerprints in a heavy-fermion database*, `arXiv:2612.09985` (`Condensed Matter & Statistical Curation, Benford TVD Diagnostics (cond-mat.str-el)`)
- **Contribution:** [#22765 — `contributions/2026-12-09_benford_heavy_fermion_tvd/NOTE.md`](../contributions/2026-12-09_benford_heavy_fermion_tvd/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25106` | **Verifier SHA-256:** `286b213d75d46c469a16df8d484c4c041abe2514d92e60b1cef238d00f23ff36`
- **Verification:** **CLEAN PASS** — `python -W error verify_benford_heavy_fermion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BenfordHeavyFermionTVD.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over Benford telescoping product (10), discrete simplex TVD triangle inequality, and decimal-shift quantization bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including tvd3Cleared_triangle, tvd_diff_le_triangle, and benford_telescope_prod_2_to_10 (ALL_ZERO_BAD)
