# The Landsberg--Berwald problem at finite regularity (`arXiv:2612.09860`)

- **Cycle:** `#2804` | **Contrib:** `#23194` | **Sweep:** `#25705`
- **Opportunity ID:** `OPP-2026-12-10-25610`
- **Domain:** `Finsler & Differential Geometry, Landsberg-Berwald Problem at Finite Regularity (math.DG)`
- **Python Verifier (`-W error`):** [`verify_landsberg_berwald.py`](./verify_landsberg_berwald.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=404402ac3dde88ef7a898ce70123c88f694edee4237b6e119e9efc24ad6cdca7`
- **Lean 4.36.0 Module:** [`lean/LandsbergBerwaldReg.lean`](./lean/LandsbergBerwaldReg.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies C^{a,r} multi-index lattice counts (n=4: 210 < 360 < 1056 < 2114; gain B in C^{2,2}=45), quadratic spray zero 3rd-diff/Euler 2Q=50, and Killing Bianchi cycle=0.

- Verified 3 exact-Q suites covering C^{a,r} derivative-gain lattices, vanishing Berwald 3rd finite differences, and 3x3x3 cyclic Killing-Bianchi identity
- Formalized 20 Init-only Lean 4.36.0 theorems including reg_class_monotone, quadEnergy_euler, and cyclic_killing_bianchi (ALL_ZERO_BAD)
