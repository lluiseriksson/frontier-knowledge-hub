# formal-papers-2026: ArcMark Distortion-Free Multi-Byte LLM Watermark (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Gilani-Vithana-Long), [github:google-deepmind/formal-papers-2026/2602.07235](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07235)
- **Date (UTC):** 2026-12-16T11:53:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d1c2bd3337b49043`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_arcmark_llm_watermark.py`](src/verify_gdm_arcmark_llm_watermark.py), [`lean/GdmArcmarkLlmWatermark.lean`](lean/GdmArcmarkLlmWatermark.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.07235](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07235)) formalizes Gilani, Vithana, and Long's ArcMark distortion-free multi-byte LLM watermark via optimal transport in Lean 4.

## Our Verified Contribution

1. **Universal Optimal-Transport Watermark Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q ArcMark LLM Watermark Audit (Python `0/0/0`, `d1c2bd3337b49043`):** exact rational/integer audit.
