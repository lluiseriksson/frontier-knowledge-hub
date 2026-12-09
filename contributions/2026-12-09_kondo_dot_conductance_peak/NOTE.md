# Reflection phase of a Kondo quantum dot probed by Fabry-Pérot interferometry (`arXiv:2612.11011`)

- **Cycle:** `#2322` | **Contrib:** `#19668` | **Sweep:** `#21664`
- **Opportunity ID:** `OPP-2026-12-09-21694`
- **Domain:** `Kondo Quantum Dot Fabry-Perot Scattering (cond-mat.str-el)`
- **Python Verifier (`-W error`):** [`verify_kondo_dot_conductance_peak.py`](./verify_kondo_dot_conductance_peak.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c436bc23ed17d69829c9c08b10e0f5e1e78f9229c275b11241fca07ae280b2f7`
- **Lean 4.36.0 Module:** [`lean/KondoDotConductancePeak.lean`](./lean/KondoDotConductancePeak.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Landauer coupling asymmetry (gl+gr)^2 - 4*gl*gr = (gl-gr)^2 >= 0 and S_dot unitary reflection-transmission conservation |r|^2 + |t|^2 = 1.

- Verified 3 exact-Q Fabry-Perot scattering matrices confirming unitarity and symmetric conductance resonance peak
- Formalized 20 Init-only Lean 4.36.0 theorems including asymGap_factored, unitDetNum_unitary, and landauer_le_one (ALL_ZERO_BAD)
