# Sweep #26731 — The Post Correspondence Problem with Four Pairs (`arXiv:2612.09469`, Cycle #2940)

- **Date:** 2026-12-10
- **Paper:** *The Post Correspondence Problem with Four Pairs*, `arXiv:2612.09469` (`Formal Languages & Computability (cs.FL)`)
- **Contribution:** [#24085 — `contributions/2026-12-10_pcp_four_pairs_tag/NOTE.md`](../contributions/2026-12-10_pcp_four_pairs_tag/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26636` | **Verifier SHA-256:** `ff95cdb99316f24c552ba226a86020a1183a41acb54e93280d88654c81a31ac9`
- **Verification:** **CLEAN PASS** — `python -W error verify_pcp_four_pairs.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PCPFourPairsTag.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact discrete suites covering guard spacing (k=3, q=4), multi-step binary tag simulation, and 4-pair PCP group concatenation
- Formalized 20 Init-only Lean 4.36.0 theorems including guard_spacing_step, tag_guard_length_step, and word_concat_assoc (ALL_ZERO_BAD)
