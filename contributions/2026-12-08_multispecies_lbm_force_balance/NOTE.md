# A multispecies lattice Boltzmann framework towards plasma-like systems (`arXiv:2612.11266`)

- **Cycle:** `#2205` | **Contrib:** `#18871` | **Sweep:** `#20657`
- **Opportunity ID:** `OPP-2026-12-08-20687`
- **Domain:** `Multispecies Plasma Lattice Boltzmann Physics (physics.comp-ph)`
- **Python Verifier (`-W error`):** [`verify_multispecies_lbm_force_balance.py`](./verify_multispecies_lbm_force_balance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=425c1362ceeb57bdbd377006d037f7befebca874b5113963d66582b95826883b`
- **Lean 4.36.0 Module:** [`lean/MultispeciesLbmForceBalance.lean`](./lean/MultispeciesLbmForceBalance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact multispecies internal momentum conservation sum F_{s,int} = 0, pairwise antisymmetry, and three-species cycle cancellation.

- Verified 3 exact-Q multispecies coupled LBM mixtures confirming zero net internal momentum exchange and external force conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including pairIntForce_antisymm, twoSpeciesNet_conserved, and threeCycleSum_zero (ALL_ZERO_BAD)
