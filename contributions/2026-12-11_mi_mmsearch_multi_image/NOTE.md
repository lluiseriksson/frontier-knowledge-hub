# MI-MMSearch: Multi-Image Vision Centric Benchmark for Multimodal Agentic Search (`arXiv:2612.17347`)

- **Cycle:** `#3445` | **Contrib:** `#27200` | **Sweep:** `#30351`
- **Opportunity ID:** `OPP-2026-12-11-30256`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV); Artificial Intelligence (cs.AI); Information Retrieval (cs.IR)`
- **Python Verifier (`-W error`):** [`verify_mi_mmsearch_multi_image.py`](./verify_mi_mmsearch_multi_image.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b1213fe1349851bce1e2c1201282968b082a008f0e7fcc6c1bd208925bcad790`
- **Lean 4.36.0 Module:** [`MiMmsearchMultiImage.lean`](./MiMmsearchMultiImage.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 339-question multi-image benchmark split (113/121/105 across 1/2/3 images) & monotonic accuracy degradation as image cardinality grows, entity ranking score monotonicity & 3/10 floor bounds, and exact multimodal agentic retrieval invariants.

- Verified 3 exact-Q benchmark-scoring suites confirming the 113+121+105=339 cardinality partition, 3/10 entity salience floor, and strict score monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including benchmark_339_questions_split, image_cardinality_1_2_3, and accuracy_degrades_with_images (ALL_ZERO_BAD)
