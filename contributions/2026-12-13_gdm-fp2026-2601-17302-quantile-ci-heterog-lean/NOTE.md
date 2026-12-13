# formal-papers-2026: Tighter Quantile Confidence Intervals for Heterogeneous Data (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Einmahl-He), [github:google-deepmind/formal-papers-2026/2601.17302](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17302)
- **Date (UTC):** 2026-12-13T19:10:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f7ad6bd779a4576a`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_quantile_ci_heterog.py`](src/verify_gdm_quantile_ci_heterog.py), [`lean/GdmQuantileCiHeterog.lean`](lean/GdmQuantileCiHeterog.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.17302](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17302)) formalizes Einmahl and He's tighter quantile confidence intervals for heterogeneous data in Lean 4.

## Our Verified Contribution

1. **Universal Heterogeneous-Quantile Coverage Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Heterogeneous Quantile CI Audit (Python `0/0/0`, `f7ad6bd779a4576a`):** exact rational/integer audit.
