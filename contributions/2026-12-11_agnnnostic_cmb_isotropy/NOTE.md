# Testing Statistical Isotropy in the Cosmic Microwave Background with aGNNostic (`arXiv:2612.17108`)

- **Cycle:** `#3606` | **Contrib:** `#27721` | **Sweep:** `#30957`
- **Opportunity ID:** `OPP-2026-12-11-30417`
- **Domain:** `Cosmology and Nongalactic Astrophysics (astro-ph.CO)`
- **Python Verifier (`-W error`):** [`verify_agnnnostic_cmb_isotropy.py`](./verify_agnnnostic_cmb_isotropy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d3f6f286d54143fceff8e764f6651163ae0609e9809ceab449733611d66e12b8`
- **Lean 4.36.0 Module:** [`AgnnnosticCmbIsotropy.lean`](./AgnnnosticCmbIsotropy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies O(3)-invariant multipole-vector (MV) graph architecture for CMB statistical isotropy tests across 3-torus, Bianchi VII_0, and dipole/quadrupole modulations (eq:pol_mvs, eq:pooling, eq:alternative_pooling, eq:normalization_bianchi): 19 multipoles l=2..20 yielding 209 MVs and R^{51} pooled representation, plus sensitivity boosts L=0.45->0.75 & eta=0.80->0.45.

- Verified 3 exact-Q CMB-GNN suites confirming MV node count sum_{l=2}^{20} l = 209, 32+19=51 pooling geometry, and spectral/geometric anisotropy thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including mv_node_count_identity, pooling_dimension_51, and edge_delta_ell_binary (ALL_ZERO_BAD)
