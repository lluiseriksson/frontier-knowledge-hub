# On the Physical Emulability of RIS-Assisted Over-the-Air Neural Computation (`arXiv:2612.15405`)

- **Cycle:** `#3434` | **Contrib:** `#26804` | **Sweep:** `#29895`
- **Opportunity ID:** `OPP-2026-12-11-29800`
- **Domain:** `Information Theory (cs.IT); Emerging Technologies (cs.ET); Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_ris_ota_emulability_floor.py`](./verify_ris_ota_emulability_floor.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=20b95af503997160cae0678f751b9acc5678a18e6c021bc40cffee5292f60fe4`
- **Lean 4.36.0 Module:** [`RisOtaEmulabilityFloor.lean`](./RisOtaEmulabilityFloor.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact orthogonal projection P_S onto complex-linear channel subspace S_C (eq:complex_space) yielding Pythagoras identity ||W_1 - H||_F^2 = E_str + ||H - P_S(W_1)||_F^2 (eq:structural_floor), Cauchy-Riemann characterization E_str = 0, and emulability-vs-noise transition.

- Verified 3 exact-Q RIS-WPNN suites confirming orthogonal S_C subspace projection & Pythagoras floor E_str=20, Cauchy-Riemann zero-floor condition, and SNR regime crossover
- Formalized 20 Init-only Lean 4.36.0 theorems including complex_projection_pythagoras_diagonal, structural_floor_lower_bound_diag, and structural_floor_zero_iff_complex (ALL_ZERO_BAD)
