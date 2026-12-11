# Thermal collapse and dynamical narrowing of a Th-229 nuclear clock transition in Calcium Fluoride (`arXiv:2612.15403`)

- **Cycle:** `#3436` | **Contrib:** `#27191` | **Sweep:** `#30342`
- **Opportunity ID:** `OPP-2026-12-11-30247`
- **Domain:** `Materials Science (cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_th229_nuclear_clock_narrowing.py`](./verify_th229_nuclear_clock_narrowing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=347a5d6527d2e7f8239de0a5ee6b561020cc1028a541ab5237ca8f9d2d2a209c`
- **Lean 4.36.0 Module:** [`Th229NuclearClockNarrowing.lean`](./Th229NuclearClockNarrowing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Th-229 nuclear quadrupole splitting zero-trace invariant for I_g = 5/2 & I_e = 3/2 (eq:HQ_PAS), Laplace EFG trace identity V_xx + V_yy + V_zz = 0 collapsing under C_3v 3-site fluoride hopping matrix V (eigenvalues 2v, -v), and E_a = 132 +- 8 +- 10 meV window.

- Verified 3 exact-Q Th-229:CaF2 spectroscopy suites confirming exact nuclear quadrupole zero-trace levels, C_3v EFG motional collapse, and 114-150 meV activation range
- Formalized 20 Init-only Lean 4.36.0 theorems including efg_laplace_trace_zero, efg_asymmetry_ratio_exact, and quadrupole_ground_trace_zero (ALL_ZERO_BAD)
