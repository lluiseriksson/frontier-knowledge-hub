# Code2LiveDeck: Agentic Generation of Dynamic Presentations (`arXiv:2612.11425`)

- **Cycle:** `#2144` | **Contrib:** `#18810` | **Sweep:** `#20596`
- **Opportunity ID:** `OPP-2026-12-08-20626`
- **Domain:** `Agentic Presentation Generation & Stratified Weights (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_code2livedeck_partition_weights.py`](./verify_code2livedeck_partition_weights.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=49d21afb810bfe2c03bfce69fa48c2c473069512a7db7167dd8992b88fcb6b5e`
- **Lean 4.36.0 Module:** [`lean/Code2LiveDeckPartitionWeights.lean`](./lean/Code2LiveDeckPartitionWeights.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact unit probability sums for horizon rubric weights w^H = 1/(N_H |M_k^H|) and sqrt(L) stratified presentation groups.

- Verified 4 exact-Q horizon rubric uniform masses and square-length stratified presentation sampling weights
- Formalized 20 Init-only Lean 4.36.0 theorems including deckSplit2_pos, horizonMass_mono_w, and stratMix_mono_e (ALL_ZERO_BAD)
