# Sweep #19976 — Strong semiclassical limit of the scattering states for the Hartree equation (`arXiv:2612.11215`, Cycle #1969)

- **Date:** 2026-12-08
- **Paper:** *Strong semiclassical limit of the scattering states for the Hartree equation*, `arXiv:2612.11215` (`Analysis of PDEs & Semiclassical Limits (math.AP)`)
- **Contribution:** [#18480 — `contributions/2026-12-08_hartree_vlasov_semiclassical_scattering/NOTE.md`](../contributions/2026-12-08_hartree_vlasov_semiclassical_scattering/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20006` | **Verifier SHA-256:** `20eae0cfbcfdca6ee3361e5c573bc74fa397a713fc6ac45f2341087b6d314427`
- **Verification:** **CLEAN PASS** — `python -W error verify_hartree_vlasov_semiclassical_scattering.py` -> `CHECKS=17`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HartreeVlasovSemiclassicalScattering.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 17 exact-Q commutator trace/purity conservation laws, antisymmetric Vlasov pair forces, and 1 < a < 5/3 scaling brackets
- Formalized 20 Init-only Lean 4.36.0 theorems including commTrace2_vanishes, pairForce_action_reaction_zero, and vlasov_transport_char_shift (ALL_ZERO_BAD)
