# DocTwin: A Paired, Factorized Dataset for Generative Document Forgery Detection (`arXiv:2612.17277`)

- **Cycle:** `#3504` | **Contrib:** `#27259` | **Sweep:** `#30410`
- **Opportunity ID:** `OPP-2026-12-11-30315`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV); Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_doctwin_document_forgery.py`](./verify_doctwin_document_forgery.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=51de1aac341f363b102195454fa59c67d52568edf2fc08da767fd6f04366358d`
- **Lean 4.36.0 Module:** [`DocTwinDocumentForgery.lean`](./DocTwinDocumentForgery.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies DocTwin 43,300-pair dataset split (32k train / 3.7k val / 7.6k test across 6 corpora & 3 scopes), +10% AUC gain (0.87 vs 0.77 Opus 5) at <= 1/5 false-alarm rate (6% vs 33%), and Qwen3-VL-8B localization jump from 41% to 75%.

- Verified 3 exact-Q DocTwin forensics suites confirming 43,300-pair split accounting, 0.87 AUC & 6% <= 33%/5 FPR bound, and +34% localization improvement
- Formalized 20 Init-only Lean 4.36.0 theorems including doctwin_dataset_total_43300, doctwin_fpr_at_most_fifth, and qwen3_localization_gain_34_pct (ALL_ZERO_BAD)
