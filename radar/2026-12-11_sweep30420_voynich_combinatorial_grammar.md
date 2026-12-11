# Sweep #30420 — Combinatorial grammar without lexical conservation in the Voynich codex (`arXiv:2612.17262`, Cycle #3514)

- **Date:** 2026-12-11
- **Paper:** *Combinatorial grammar without lexical conservation in the Voynich codex*, `arXiv:2612.17262` (`Computation and Language (cs.CL)`)
- **Contribution:** [#27269 — `contributions/2026-12-11_voynich_combinatorial_grammar/NOTE.md`](../contributions/2026-12-11_voynich_combinatorial_grammar/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30325` | **Verifier SHA-256:** `e3d54f062bc7f42c14dbac31e08fedb756596dbaf326900091820f857c2b8366`
- **Verification:** **CLEAN PASS** — `python -W error verify_voynich_combinatorial_grammar.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VoynichCombinatorialGrammar.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quantitative-philology suites confirming 125/226 blind split, 91.9%/98.3% class/topology prediction hierarchy, and >39x wrapping ratio
- Formalized 20 Init-only Lean 4.36.0 theorems including blind_partition_majority, enrichment_ratio_exceeds_39, and topology_exceeds_class_pred (ALL_ZERO_BAD)
