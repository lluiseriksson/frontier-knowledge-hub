# Sweep #20657 — A multispecies lattice Boltzmann framework towards plasma-like systems (`arXiv:2612.11266`, Cycle #2205)

- **Date:** 2026-12-08
- **Paper:** *A multispecies lattice Boltzmann framework towards plasma-like systems*, `arXiv:2612.11266` (`Multispecies Plasma Lattice Boltzmann Physics (physics.comp-ph)`)
- **Contribution:** [#18871 — `contributions/2026-12-08_multispecies_lbm_force_balance/NOTE.md`](../contributions/2026-12-08_multispecies_lbm_force_balance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20687` | **Verifier SHA-256:** `425c1362ceeb57bdbd377006d037f7befebca874b5113963d66582b95826883b`
- **Verification:** **CLEAN PASS** — `python -W error verify_multispecies_lbm_force_balance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MultispeciesLbmForceBalance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multispecies coupled LBM mixtures confirming zero net internal momentum exchange and external force conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including pairIntForce_antisymm, twoSpeciesNet_conserved, and threeCycleSum_zero (ALL_ZERO_BAD)
