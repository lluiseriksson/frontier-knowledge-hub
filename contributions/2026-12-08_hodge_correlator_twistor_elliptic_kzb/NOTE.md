# Hodge Correlator Twistor Connection and the Elliptic KZB Connection over a Once-Punctured Elliptic Curve (`arXiv:2612.11537`)

- **Cycle:** `#1797` | **Contrib:** `#18308` | **Sweep:** `#19804`
- **Opportunity ID:** `OPP-2026-12-08-19834`
- **Domain:** `Quantum Algebra & Elliptic Connections (math.QA, math.AG)`
- **Python Verifier (`-W error`):** [`verify_hodge_correlator_twistor_elliptic_kzb.py`](./verify_hodge_correlator_twistor_elliptic_kzb.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=f57a589b869a8edc189aa7b4874c7b1321a55392763d723ba1d3154dea6ed4a3`
- **Lean 4.36.0 Module:** [`lean/HodgeCorrelatorTwistorEllipticKzb.lean`](./lean/HodgeCorrelatorTwistorEllipticKzb.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Relates Goncharov's Hodge correlator twistor connection to the flat elliptic KZB connection via Kronecker-Jacobi odd-symmetry and Fay trisecant identities.

- Verified symmetry F(x,y)=F(y,x), odd parity -F(-x,-y), and the exact rational Fay trisecant equation alongside sl_2 Chevalley bracket identities for Maurer-Cartan flatness
- Formalized 20 Init-only Lean 4.36.0 theorems for Fay numerator/denominator parity, Kronecker pole shift invariance, and sl_2 Cartan-Casimir traces (ALL_ZERO_BAD)
