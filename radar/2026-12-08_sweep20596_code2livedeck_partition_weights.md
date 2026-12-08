# Sweep #20596 — Code2LiveDeck: Agentic Generation of Dynamic Presentations (`arXiv:2612.11425`, Cycle #2144)

- **Date:** 2026-12-08
- **Paper:** *Code2LiveDeck: Agentic Generation of Dynamic Presentations*, `arXiv:2612.11425` (`Agentic Presentation Generation & Stratified Weights (cs.AI)`)
- **Contribution:** [#18810 — `contributions/2026-12-08_code2livedeck_partition_weights/NOTE.md`](../contributions/2026-12-08_code2livedeck_partition_weights/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20626` | **Verifier SHA-256:** `49d21afb810bfe2c03bfce69fa48c2c473069512a7db7167dd8992b88fcb6b5e`
- **Verification:** **CLEAN PASS** — `python -W error verify_code2livedeck_partition_weights.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Code2LiveDeckPartitionWeights.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q horizon rubric uniform masses and square-length stratified presentation sampling weights
- Formalized 20 Init-only Lean 4.36.0 theorems including deckSplit2_pos, horizonMass_mono_w, and stratMix_mono_e (ALL_ZERO_BAD)
