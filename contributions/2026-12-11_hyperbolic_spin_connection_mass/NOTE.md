# Spin Connection Can Switch Interaction-Driven Mass Generation on Hyperbolic Lattices (`arXiv:2612.17328`)

- **Cycle:** `#3463` | **Contrib:** `#27218` | **Sweep:** `#30369`
- **Opportunity ID:** `OPP-2026-12-11-30274`
- **Domain:** `Strongly Correlated Electrons (cond-mat.str-el); High Energy Physics - Lattice (hep-lat); High Energy Physics - Theory (hep-th)`
- **Python Verifier (`-W error`):** [`verify_hyperbolic_spin_connection_mass.py`](./verify_hyperbolic_spin_connection_mass.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=69273f5996b16468b9aa911def9697e4cab49c3790fc3ea66e04005e785da013`
- **Lean 4.36.0 Module:** [`HyperbolicSpinConnectionMass.lean`](./HyperbolicSpinConnectionMass.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gauss-Bonnet hyperbolic spin-connection holonomy (p-2)q - 2p = (p-2)(q-2) - 4 (eq:holonomy) & Kasteleyn parity switch between {10,3} (Phi_K/pi = 4 even) and {12,3} (Phi_K/pi = 5 odd, Phi_SC = pi), half-filled Hubbard particle-hole splitting, and U_* = 2 q V_* Stoner/CDW duality.

- Verified 3 exact-Q hyperbolic-Hubbard suites confirming Gauss-Bonnet holonomy & {10,3}/{12,3} Kasteleyn parity reversal, Hubbard doublon splitting, and Stoner-CDW criticality
- Formalized 20 Init-only Lean 4.36.0 theorems including gauss_bonnet_holonomy_identity, stoner_cdw_duality_ratio, and quasiparticle_gap_ge_bare (ALL_ZERO_BAD)
