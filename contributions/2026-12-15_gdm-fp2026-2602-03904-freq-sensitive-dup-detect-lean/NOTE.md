# formal-papers-2026: Frequency Sensitive Duplicate Detection (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Chatterjee-Mukherjee), [github:google-deepmind/formal-papers-2026/2602.03904](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.03904)
- **Date (UTC):** 2026-12-15T12:36:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ff4a751537c294d3`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_freq_sensitive_dup_detect.py`](src/verify_gdm_freq_sensitive_dup_detect.py), [`lean/GdmFreqSensitiveDupDetect.lean`](lean/GdmFreqSensitiveDupDetect.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.03904](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.03904)) formalizes Chatterjee and Mukherjee's frequency-sensitive duplicate detection using multi-metric spaces in Lean 4.

## Our Verified Contribution

1. **Universal Multi-Metric Deduplication Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Frequency Duplicate Detection Audit (Python `0/0/0`, `ff4a751537c294d3`):** exact rational/integer audit.
