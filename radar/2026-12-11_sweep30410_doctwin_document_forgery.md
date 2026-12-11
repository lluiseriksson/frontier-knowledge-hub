# Sweep #30410 — DocTwin: A Paired, Factorized Dataset for Generative Document Forgery Detection (`arXiv:2612.17277`, Cycle #3504)

- **Date:** 2026-12-11
- **Paper:** *DocTwin: A Paired, Factorized Dataset for Generative Document Forgery Detection*, `arXiv:2612.17277` (`Computer Vision and Pattern Recognition (cs.CV); Artificial Intelligence (cs.AI)`)
- **Contribution:** [#27259 — `contributions/2026-12-11_doctwin_document_forgery/NOTE.md`](../contributions/2026-12-11_doctwin_document_forgery/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30315` | **Verifier SHA-256:** `51de1aac341f363b102195454fa59c67d52568edf2fc08da767fd6f04366358d`
- **Verification:** **CLEAN PASS** — `python -W error verify_doctwin_document_forgery.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DocTwinDocumentForgery.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q DocTwin forensics suites confirming 43,300-pair split accounting, 0.87 AUC & 6% <= 33%/5 FPR bound, and +34% localization improvement
- Formalized 20 Init-only Lean 4.36.0 theorems including doctwin_dataset_total_43300, doctwin_fpr_at_most_fifth, and qwen3_localization_gain_34_pct (ALL_ZERO_BAD)
