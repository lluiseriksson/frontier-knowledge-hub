# Beyond Surface Fairness: A Bidirectional, Attribute-Level Diagnostic Framework for Measuring Implicit Bias in Generative LLMs (`arXiv:2612.10697`)

- **Cycle:** `#2473` | **Contrib:** `#20978` | **Sweep:** `#23149`
- **Opportunity ID:** `OPP-2026-12-09-22675`
- **Domain:** `LLM Fairness Auditing & Bidirectional Attribute Parity (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_bidirectional_attribute_parity.py`](./verify_bidirectional_attribute_parity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=53b9db56d59be2cf16fe880649883679e68eb7b9db1331f72c04b6590d495371`
- **Lean 4.36.0 Module:** [`lean/BidirectionalAttributeParity.lean`](./lean/BidirectionalAttributeParity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies disjoint gendered token count conservation cf + cm + cu = N, bidirectional bias gap antisymmetry, and majority-vs-firsthit audit logic.

- Verified 3 exact exclusivity/majority consensus rules, disjoint lexicon token count conservation, and parity gap |cf - cm| bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including female_le_total, bias_gap_antisymm, and max_attr_le_sum (ALL_ZERO_BAD)
