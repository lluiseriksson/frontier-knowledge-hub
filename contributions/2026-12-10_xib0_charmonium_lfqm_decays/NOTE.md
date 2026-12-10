# Xi_b^0 -> Xi^0 J/psi and Xi_b^0 -> Xi^0 psi(2S) decays in the light-front quark model (`arXiv:2612.09714`)

- **Cycle:** `#2844` | **Contrib:** `#23234` | **Sweep:** `#25745`
- **Opportunity ID:** `OPP-2026-12-10-25650`
- **Domain:** `High Energy Particle Physics, Light-Front Quark Model Decays (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_xib0_charmonium_decays.py`](./verify_xib0_charmonium_decays.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f6b7018d70dbea57f168a6bd0b5aa078340cc38879af90d7f7951cb20e0ae9a9`
- **Lean 4.36.0 Module:** [`XiB0CharmoniumLFQM.lean`](./XiB0CharmoniumLFQM.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Kallen triangle factorization for J/psi (3097 MeV) and psi(2S) (3686 MeV), p_c^2-free energy difference E_f^2 - E_V^2 = M_f^2 - m_V^2, f_L + f_T = 1, and LHCb 1-sigma match.

- Verified 3 exact-Q suites covering Kallen triangle factorizations, polarization conservation, LFQM invariant mass M_0^2 identity, and R_psi(2S)/J/psi 1-sigma agreement
- Formalized 20 Init-only Lean 4.36.0 theorems including energy_diff_independent_of_pc, kallen_equal_ab_square, and pseudoscalar_phase_factor_monotone (ALL_ZERO_BAD)
