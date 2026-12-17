# formal-papers-2026: Hybrid Clinical EEG Report Generation with Guaranteed Accuracy (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Zhang-Luo-Gu-Ma), [github:google-deepmind/formal-papers-2026/2602.10544](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10544)
- **Date (UTC):** 2026-12-17T12:46:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`46d42f2697ff4e74`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_eeg_compression_precision.py`](src/verify_gdm_eeg_compression_precision.py), [`lean/GdmEegCompressionPrecision.lean`](lean/GdmEegCompressionPrecision.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.10544](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10544)) formalizes Zhang, Luo, Gu, and Ma's compression-precision hybrid architecture for clinical EEG report generation in Lean 4.

## Our Verified Contribution

1. **Universal Compression-Measurement Fidelity Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q EEG Compression-Precision Audit (Python `0/0/0`, `46d42f2697ff4e74`):** exact rational/integer audit.
