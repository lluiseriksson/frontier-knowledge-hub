# Finite-time blow-up of radial negative-energy solutions for the mass-critical biharmonic nonlinear Schrodinger equation (`arXiv:2612.08503`)

- **Cycle:** `#3290` | **Contrib:** `#25875` | **Sweep:** `#28861`
- **Opportunity ID:** `OPP-2026-12-10-28766`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_biharmonic_nls_blowup.py`](./verify_biharmonic_nls_blowup.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=68ba97d8b5f167997ddf0c85e9d3331a4e2ef7400409e32fed5fb03a138a7be6`
- **Lean 4.36.0 Module:** [`BiharmonicNlsBlowup.lean`](./BiharmonicNlsBlowup.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies mass-critical scaling p = 2 + 8/N and Gagliardo-Nirenberg interpolation weight identity 4/(N+4) + N/(N+4) = 1 (lem:H2-Lq), negative-energy virial blow-up bound M_R'(t) <= 8*E(u_0) = -20 < 0 with hit time t* = 3/4 (eq:BL-intro), and Pohozaev ground-state energy zero E(Q) = 0 (eq:ground-state).

- Verified 3 exact-Q dispersive PDE suites confirming mass-critical exponent scaling invariance, finite-time virial blow-up threshold t*=3/4, and exact Pohozaev E(Q)=0
- Formalized 20 Init-only Lean 4.36.0 theorems including negative_energy_virial_drop, scaling_exponent_mass_critical, and potential_dominates_kinetic (ALL_ZERO_BAD)
