# Field-induced shift and broadening of the superconducting transition in strained epitaxial V/Pd bilayers (`arXiv:2612.17190`)

- **Cycle:** `#3569` | **Contrib:** `#27684` | **Sweep:** `#30920`
- **Opportunity ID:** `OPP-2026-12-11-30380`
- **Domain:** `Materials Science (cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_strained_epitaxial_v_pd_bilayers.py`](./verify_strained_epitaxial_v_pd_bilayers.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0008bbf0e25781119dfed7b542ef03ded8f754dcf9df5165bb5359ed5ce3ece7`
- **Lean 4.36.0 Module:** [`StrainedEpitaxialVPdBilayers.lean`](./StrainedEpitaxialVPdBilayers.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies strained V/Pd superconducting bilayer scaling (122 A vs 90 A; eq:GL, eq:Tstar, eq:elastic): GL temperature-field shift collapse S*(T_c - T*) = S*(T_c - T) - mu0*H, Poisson out-of-plane expansion under in-plane compression a_in < a_V, and 16-denominator AL fluctuations.

- Verified 3 exact-Q superconductivity suites confirming GL collapse T* invariance, biaxial Poisson c-axis expansion, and van der Pauw permutation laws
- Formalized 20 Init-only Lean 4.36.0 theorems including gl_effective_temp_shift_cleared, biaxial_compressive_strain_expands_c, and bilayer_thickness_difference (ALL_ZERO_BAD)
