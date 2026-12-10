# The Post Correspondence Problem with Four Pairs (`arXiv:2612.09469`)

- **Cycle:** `#2940` | **Contrib:** `#24085` | **Sweep:** `#26731`
- **Opportunity ID:** `OPP-2026-12-10-26636`
- **Domain:** `Formal Languages & Computability (cs.FL)`
- **Python Verifier (`-W error`):** [`verify_pcp_four_pairs.py`](./verify_pcp_four_pairs.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ff95cdb99316f24c552ba226a86020a1183a41acb54e93280d88654c81a31ac9`
- **Lean 4.36.0 Module:** [`PCPFourPairsTag.lean`](./PCPFourPairsTag.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies tag-guard word length |P| = 1 + q*k eq:tag-guard, modular track-guard invariance rho + j + 1 = 0 mod k eq:trackguard, traversal offset eq:traverse, and exact cyclic-tag/tag/PCP(4) step simulation thm:main.

- Verified 3 exact discrete suites covering guard spacing (k=3, q=4), multi-step binary tag simulation, and 4-pair PCP group concatenation
- Formalized 20 Init-only Lean 4.36.0 theorems including guard_spacing_step, tag_guard_length_step, and word_concat_assoc (ALL_ZERO_BAD)
