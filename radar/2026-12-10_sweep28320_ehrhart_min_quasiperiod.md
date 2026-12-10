# Sweep #28320 — A polynomial time algorithm for the minimum period of an Ehrhart quasi-polynomial (`arXiv:2612.08810`, Cycle #3194)

- **Date:** 2026-12-10
- **Paper:** *A polynomial time algorithm for the minimum period of an Ehrhart quasi-polynomial*, `arXiv:2612.08810` (`Combinatorics (math.CO)`)
- **Contribution:** [#25449 — `contributions/2026-12-10_ehrhart_min_quasiperiod/NOTE.md`](../contributions/2026-12-10_ehrhart_min_quasiperiod/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28225` | **Verifier SHA-256:** `c7e020fd186af7c23b0a954a42a968873e907e8462dab45a40cc3aafc589cdb9`
- **Verification:** **CLEAN PASS** — `python -W error verify_ehrhart_min_quasiperiod.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EhrhartMinQuasiperiod.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Ehrhart/harmonic suites confirming exact forward-difference scaling for d=2, s=1, cubic kernel odd symmetry K(-u)=-K(u), and Fejer correlation rounding threshold
- Formalized 20 Init-only Lean 4.36.0 theorems including forward_diff_linear, cubic_kernel_odd_symmetry, and autocorrelation_c0_nonneg (ALL_ZERO_BAD)
