# formal-papers-2026: Relaxed Triangle Inequality for Gaussian KL Divergence (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Xiao-Zhang-Liu), [github:google-deepmind/formal-papers-2026/2602.02577](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.02577)
- **Date (UTC):** 2026-12-15T06:22:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b28466b2563cb70b`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_relaxed_triangle_kl_gauss.py`](src/verify_gdm_relaxed_triangle_kl_gauss.py), [`lean/GdmRelaxedTriangleKlGauss.lean`](lean/GdmRelaxedTriangleKlGauss.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.02577](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.02577)) formalizes Xiao, Zhang, and Liu's relaxed triangle inequality for KL divergence between multivariate Gaussians in Lean 4.

## Our Verified Contribution

1. **Universal Gaussian-KL Quasi-Metric Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Gaussian KL Relaxed Triangle Audit (Python `0/0/0`, `b28466b2563cb70b`):** exact rational/integer audit.
