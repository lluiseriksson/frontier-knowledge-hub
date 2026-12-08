# Sharp Upper Bounds for Critical Sets of Harmonic Functions (`arXiv:2612.11442`)

- **Cycle:** `#1814` | **Contrib:** `#18325` | **Sweep:** `#19821`
- **Opportunity ID:** `OPP-2026-12-08-19851`
- **Domain:** `Harmonic Analysis & Elliptic PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_critical_sets_harmonic_functions.py`](./verify_critical_sets_harmonic_functions.py) — `CHECKS=38`, `OVERALL: ALL PASS`, `CERT_SHA256=fc3217d5e5f506f815ff6210ca2f8545ff9106daaae1fdefda5fcfea0663feca`
- **Lean 4.36.0 Module:** [`lean/CriticalSetsHarmonicFunctions.lean`](./lean/CriticalSetsHarmonicFunctions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves quadratic critical-set measure bound H^{n-2}(C(u) cap B_1) <= C_n N^2 and nonnegativity of the Radon density (4 pi log(2) s^2 - 2 pi s) dH^{n-2} for all vanishing orders s >= 1.

- Verified exact Q alternating/Machin series brackets establishing 4 pi log(2) s^2 - 2 pi s > 0 for all s >= 1 alongside C_n N^2 and Remez L^p bounds
- Formalized 20 Init-only Lean 4.36.0 theorems proving scaled Radon density positivity across ALL vanishing orders s >= 1, quadratic frequency scaling, and cutoff radius nesting (ALL_ZERO_BAD)
