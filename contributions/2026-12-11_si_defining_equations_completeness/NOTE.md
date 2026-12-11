# Incompleteness of the system of defining equations in the International System of Units (`arXiv:2612.17099`)

- **Cycle:** `#3612` | **Contrib:** `#27727` | **Sweep:** `#30963`
- **Opportunity ID:** `OPP-2026-12-11-30423`
- **Domain:** `Classical Physics (physics.class-ph)`
- **Python Verifier (`-W error`):** [`verify_si_defining_equations_completeness.py`](./verify_si_defining_equations_completeness.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ff307d208b1eb1821b360bedafda2bd12b61ec9a606e6fa23216ca86e4ddd663`
- **Lean 4.36.0 Module:** [`SiDefiningEquationsCompleteness.lean`](./SiDefiningEquationsCompleteness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 2018 CGPM SI defining-equations rank deficit (eq:seven-const, eq:eight-const): 7 defining constants vs 8 independent base+steradian dimensions due to K_cd = 683 cd*sr/W = cd*rad^2/(kg*m^2*s^-3), resolved by promoting radian (Phi = 2*pi rad, sr = rad^2) to an 8-equation full-rank system.

- Verified 3 exact-Q metrology suites confirming 2018 exact defining integers (Delta_nu_Cs = 9192631770, c = 299792458, K_cd = 683), rank deficit 7 < 8, and 8-dim K_cd exponent vector
- Formalized 20 Init-only Lean 4.36.0 theorems including si_2018_system_incomplete, radian_completion_exact, and lumen_candela_steradian_balance (ALL_ZERO_BAD)
