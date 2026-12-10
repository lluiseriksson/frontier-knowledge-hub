# A polynomial time algorithm for the minimum period of an Ehrhart quasi-polynomial (`arXiv:2612.08810`)

- **Cycle:** `#3194` | **Contrib:** `#25449` | **Sweep:** `#28320`
- **Opportunity ID:** `OPP-2026-12-10-28225`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_ehrhart_min_quasiperiod.py`](./verify_ehrhart_min_quasiperiod.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c7e020fd186af7c23b0a954a42a968873e907e8462dab45a40cc3aafc589cdb9`
- **Lean 4.36.0 Module:** [`EhrhartMinQuasiperiod.lean`](./EhrhartMinQuasiperiod.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies iterated forward-difference period isolation Delta_m^{d-s+1} Delta_D^s L_P(t) = s! D^s Delta_m^{d-s+1} alpha_s(t) prop:difference/eq:bwithalpha, cubic smoothing kernel lem:cubic, and roundness criterion E(a) > (1/2) C_0 eq:round.

- Verified 3 exact-Q Ehrhart/harmonic suites confirming exact forward-difference scaling for d=2, s=1, cubic kernel odd symmetry K(-u)=-K(u), and Fejer correlation rounding threshold
- Formalized 20 Init-only Lean 4.36.0 theorems including forward_diff_linear, cubic_kernel_odd_symmetry, and autocorrelation_c0_nonneg (ALL_ZERO_BAD)
