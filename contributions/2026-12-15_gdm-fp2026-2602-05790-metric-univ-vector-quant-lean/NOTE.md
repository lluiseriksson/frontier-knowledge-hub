# formal-papers-2026: Price of Metric Universality in Vector Quantization (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Harbuzova-Ordentlich-Polyanskiy), [github:google-deepmind/formal-papers-2026/2602.05790](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05790)
- **Date (UTC):** 2026-12-16T01:46:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d1963884b47a5ecb`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_metric_univ_vector_quant.py`](src/verify_gdm_metric_univ_vector_quant.py), [`lean/GdmMetricUnivVectorQuant.lean`](lean/GdmMetricUnivVectorQuant.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.05790](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05790)) formalizes Harbuzova, Ordentlich, and Polyanskiy's 0.11-bit bound on metric universality in vector quantization in Lean 4.

## Our Verified Contribution

1. **Universal Rate-Distortion Universality Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Vector Quantization Universality Audit (Python `0/0/0`, `d1963884b47a5ecb`):** exact rational/integer audit.
