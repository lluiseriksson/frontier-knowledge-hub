# The Mechanical Signature of Energetic Frustration in Proteins (`arXiv:2612.09026`)

- **Cycle:** `#3109` | **Contrib:** `#24999` | **Sweep:** `#27790`
- **Opportunity ID:** `OPP-2026-12-10-27695`
- **Domain:** `Biomolecules / Physics (q-bio.BM; physics.bio-ph; physics.comp-ph)`
- **Python Verifier (`-W error`):** [`verify_protein_frustration_mech.py`](./verify_protein_frustration_mech.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ed39c7a200b3218d60da0ced1041f9cbede649cf5b125f8729ea5e0cd2c68f2c`
- **Lean 4.36.0 Module:** [`ProteinFrustrationMech.lean`](./ProteinFrustrationMech.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies GNM Kirchhoff quadratic form x^T Gamma x = sum (x_i - x_j)^2 eq:gnm_cov, cutoff extension Loewner monotonicity eq:extended/eq:energy_bound, and ESM 19-vs-20 identity eq:esm.

- Verified 3 exact-Q elastic-network suites confirming Kirchhoff quadratic energy matching and rigid-mode nullspace, cutoff extension Loewner monotonicity, and exact 20/19 leave-one-out ESM score
- Formalized 20 Init-only Lean 4.36.0 theorems including kirchhoff_single_edge_quad, cutoff_extension_monotone, and esm_twenty_vs_nineteen_mean (ALL_ZERO_BAD)
