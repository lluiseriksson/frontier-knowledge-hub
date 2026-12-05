# Pushing Feynman integrals to higher loops via direct parametric integration: Constructive Lean 4 Universal Euler-Circuit Edge Split proving a connected Feynman graph with `nEdge` internal Schwinger-parameter propagators partitioned into `1 <= nLoop` independent loop chords and `nTree` spanning-tree edges (`nLoop + nTree = nEdge`) satisfies `nTree < nEdge` and `nEdge - nLoop = nTree`.

- **Original Paper:** Lucas Cesinger, Adam Kardos, Marco Klann et al., [arXiv:2611.39615](https://arxiv.org/abs/2611.39615)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3dea336da27eee1e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_param_feyn_loop.py`](src/verify_param_feyn_loop.py), [`lean/ParamFeynLoop.lean`](lean/ParamFeynLoop.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lucas Cesinger, Adam Kardos, Marco Klann et al. ([arXiv:2611.39615](https://arxiv.org/abs/2611.39615), *Pushing Feynman integrals to higher loops via direct parametric integration*) study Pushing Feynman integrals to higher loops via direct parametric integration.

## Our Verified Contribution

1. **Universal Euler-Circuit Edge Split proving a connected Feynman graph with `nEdge` internal Schwinger-parameter propagators partitioned into `1 <= nLoop` independent loop chords and `nTree` spanning-tree edges (`nLoop + nTree = nEdge`) satisfies `nTree < nEdge` and `nEdge - nLoop = nTree`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Higher-Loop Feynman-Diagram Spanning-Tree vs Independent-Loop Edge Conservation) (Python `0/0/0`, `3dea336da27eee1e`):** exact-Q/integer verification.
