# Disentangling the causal roles of cell state and abundance in spatial omics (`arXiv:2612.11625`)

- **Cycle:** `#2075` | **Contrib:** `#18741` | **Sweep:** `#20527`
- **Opportunity ID:** `OPP-2026-12-08-20557`
- **Domain:** `Spatial Omics Causal Contrast & Fold Buffers (cs.LG, q-bio.QM)`
- **Python Verifier (`-W error`):** [`verify_spatial_omics_ring_abundance_causality.py`](./verify_spatial_omics_ring_abundance_causality.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=543df0c989e87d211574187987d78c99c38c5b589e036b1f6bc823e135bae0b9`
- **Lean 4.36.0 Module:** [`lean/SpatialOmicsRingAbundanceCausality.lean`](./lean/SpatialOmicsRingAbundanceCausality.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ring-neighborhood state mean enclosures in [min Z, max Z], counterfactual additivity tau_state(d1+d2), and 2*r_out+r_buf exclusion buffers.

- Verified 4 exact-Q ring-neighborhood cell-state average enclosures and 2*r_out+r_buf spatial cross-validation buffer thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including ringBuffer_ge_two_rout, ringSum2_shift, and tauLinear_add (ALL_ZERO_BAD)
