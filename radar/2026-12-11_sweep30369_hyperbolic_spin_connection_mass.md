# Sweep #30369 — Spin Connection Can Switch Interaction-Driven Mass Generation on Hyperbolic Lattices (`arXiv:2612.17328`, Cycle #3463)

- **Date:** 2026-12-11
- **Paper:** *Spin Connection Can Switch Interaction-Driven Mass Generation on Hyperbolic Lattices*, `arXiv:2612.17328` (`Strongly Correlated Electrons (cond-mat.str-el); High Energy Physics - Lattice (hep-lat); High Energy Physics - Theory (hep-th)`)
- **Contribution:** [#27218 — `contributions/2026-12-11_hyperbolic_spin_connection_mass/NOTE.md`](../contributions/2026-12-11_hyperbolic_spin_connection_mass/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30274` | **Verifier SHA-256:** `69273f5996b16468b9aa911def9697e4cab49c3790fc3ea66e04005e785da013`
- **Verification:** **CLEAN PASS** — `python -W error verify_hyperbolic_spin_connection_mass.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HyperbolicSpinConnectionMass.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q hyperbolic-Hubbard suites confirming Gauss-Bonnet holonomy & {10,3}/{12,3} Kasteleyn parity reversal, Hubbard doublon splitting, and Stoner-CDW criticality
- Formalized 20 Init-only Lean 4.36.0 theorems including gauss_bonnet_holonomy_identity, stoner_cdw_duality_ratio, and quasiparticle_gap_ge_bare (ALL_ZERO_BAD)
