# Examples of cohomogeneity one Einstein metrics via a structural criterion (`arXiv:2612.09848`)

- **Cycle:** `#2811` | **Contrib:** `#23201` | **Sweep:** `#25712`
- **Opportunity ID:** `OPP-2026-12-10-25617`
- **Domain:** `Differential Geometry & Einstein Manifolds, Cohomogeneity One Metrics (math.DG)`
- **Python Verifier (`-W error`):** [`verify_coho1_einstein.py`](./verify_coho1_einstein.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=982b2e4ff42a5660b35b8e354b96dfaf60e66674e484d4794bae77f76ffad6a7`
- **Lean 4.36.0 Module:** [`lean/CohoOneEinstein.lean`](./lean/CohoOneEinstein.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies structural threshold bounds chi_tilde(2,8)=49/8 < chi(2,8)=49/6, conservation Cauchy-Schwarz (n*G-H^2=27/20), Ricci trace cancellation (71/15), and A_crit=28/9.

- Verified 3 exact-Q suites covering chi/chi_tilde structural triples, Einstein conservation Cauchy-Schwarz identity, and Wang-Ziller scalar curvature root A_crit
- Formalized 20 Init-only Lean 4.36.0 theorems including coho_cauchy_schwarz_identity, coho_cs_nonneg, and ricci_a_cancellation (ALL_ZERO_BAD)
