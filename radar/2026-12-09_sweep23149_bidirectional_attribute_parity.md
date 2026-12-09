# Sweep #23149 — Beyond Surface Fairness: A Bidirectional, Attribute-Level Diagnostic Framework for Measuring Implicit Bias in Generative LLMs (`arXiv:2612.10697`, Cycle #2473)

- **Date:** 2026-12-09
- **Paper:** *Beyond Surface Fairness: A Bidirectional, Attribute-Level Diagnostic Framework for Measuring Implicit Bias in Generative LLMs*, `arXiv:2612.10697` (`LLM Fairness Auditing & Bidirectional Attribute Parity (cs.CL)`)
- **Contribution:** [#20978 — `contributions/2026-12-09_bidirectional_attribute_parity/NOTE.md`](../contributions/2026-12-09_bidirectional_attribute_parity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22675` | **Verifier SHA-256:** `53b9db56d59be2cf16fe880649883679e68eb7b9db1331f72c04b6590d495371`
- **Verification:** **CLEAN PASS** — `python -W error verify_bidirectional_attribute_parity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BidirectionalAttributeParity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact exclusivity/majority consensus rules, disjoint lexicon token count conservation, and parity gap |cf - cm| bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including female_le_total, bias_gap_antisymm, and max_attr_le_sum (ALL_ZERO_BAD)
