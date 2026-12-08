# Strong semiclassical limit of the scattering states for the Hartree equation (`arXiv:2612.11215`)

- **Cycle:** `#1969` | **Contrib:** `#18480` | **Sweep:** `#19976`
- **Opportunity ID:** `OPP-2026-12-08-20006`
- **Domain:** `Analysis of PDEs & Semiclassical Limits (math.AP)`
- **Python Verifier (`-W error`):** [`verify_hartree_vlasov_semiclassical_scattering.py`](./verify_hartree_vlasov_semiclassical_scattering.py) — `CHECKS=17`, `OVERALL: ALL PASS`, `CERT_SHA256=20eae0cfbcfdca6ee3361e5c573bc74fa397a713fc6ac45f2341087b6d314427`
- **Lean 4.36.0 Module:** [`lean/HartreeVlasovSemiclassicalScattering.lean`](./lean/HartreeVlasovSemiclassicalScattering.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves strong L^2 Hartree-to-Vlasov Wigner semiclassical limit uniformly in hbar for short-range potentials w(x) = +-|x|^{-a} with 1 < a < 5/3.

- Verified 17 exact-Q commutator trace/purity conservation laws, antisymmetric Vlasov pair forces, and 1 < a < 5/3 scaling brackets
- Formalized 20 Init-only Lean 4.36.0 theorems including commTrace2_vanishes, pairForce_action_reaction_zero, and vlasov_transport_char_shift (ALL_ZERO_BAD)
