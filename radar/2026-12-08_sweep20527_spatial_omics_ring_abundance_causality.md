# Sweep #20527 — Disentangling the causal roles of cell state and abundance in spatial omics (`arXiv:2612.11625`, Cycle #2075)

- **Date:** 2026-12-08
- **Paper:** *Disentangling the causal roles of cell state and abundance in spatial omics*, `arXiv:2612.11625` (`Spatial Omics Causal Contrast & Fold Buffers (cs.LG, q-bio.QM)`)
- **Contribution:** [#18741 — `contributions/2026-12-08_spatial_omics_ring_abundance_causality/NOTE.md`](../contributions/2026-12-08_spatial_omics_ring_abundance_causality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20557` | **Verifier SHA-256:** `543df0c989e87d211574187987d78c99c38c5b589e036b1f6bc823e135bae0b9`
- **Verification:** **CLEAN PASS** — `python -W error verify_spatial_omics_ring_abundance_causality.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpatialOmicsRingAbundanceCausality.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q ring-neighborhood cell-state average enclosures and 2*r_out+r_buf spatial cross-validation buffer thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including ringBuffer_ge_two_rout, ringSum2_shift, and tauLinear_add (ALL_ZERO_BAD)
