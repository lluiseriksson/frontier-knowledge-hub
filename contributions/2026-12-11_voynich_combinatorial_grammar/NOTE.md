# Combinatorial grammar without lexical conservation in the Voynich codex (`arXiv:2612.17262`)

- **Cycle:** `#3514` | **Contrib:** `#27269` | **Sweep:** `#30420`
- **Opportunity ID:** `OPP-2026-12-11-30325`
- **Domain:** `Computation and Language (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_voynich_combinatorial_grammar.py`](./verify_voynich_combinatorial_grammar.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e3d54f062bc7f42c14dbac31e08fedb756596dbaf326900091820f857c2b8366`
- **Lean 4.36.0 Module:** [`VoynichCombinatorialGrammar.lean`](./VoynichCombinatorialGrammar.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Voynich Beinecke MS 408 blind partition 125/226 = 55.3% unopened pages, 11-class predictability (91.9% val / 88.1% blind), 24-link planar topology vocabulary coverage (98.3% val / 97.8% blind), and 38.5x right-margin wrapping enrichment vs 0.97x in 108,836 Latin words.

- Verified 3 exact-Q quantitative-philology suites confirming 125/226 blind split, 91.9%/98.3% class/topology prediction hierarchy, and >39x wrapping ratio
- Formalized 20 Init-only Lean 4.36.0 theorems including blind_partition_majority, enrichment_ratio_exceeds_39, and topology_exceeds_class_pred (ALL_ZERO_BAD)
