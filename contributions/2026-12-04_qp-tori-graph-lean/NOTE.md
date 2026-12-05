# Graph Parameterization for Invariant Manifolds Attached to Quasi-Periodic Tori: Constructive Lean 4 Universal Hyperbolic-Torus Tangent Splitting proving ambient phase-space dimension `dTot` decomposed into center-torus dimension `1 <= dC`, stable manifold `dS`, and unstable manifold `dU` (`dC + dS + dU = dTot`) satisfies `dS + dU < dTot` and `dTot - (dS + dU) = dC`.

- **Original Paper:** Miquel Barcelona, Joan Gimeno, Marc Jorba-Cuscó, [arXiv:2611.34437](https://arxiv.org/abs/2611.34437)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b9f80c6aa92d0f0b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qp_tori_graph.py`](src/verify_qp_tori_graph.py), [`lean/QpToriGraph.lean`](lean/QpToriGraph.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Miquel Barcelona, Joan Gimeno, Marc Jorba-Cuscó ([arXiv:2611.34437](https://arxiv.org/abs/2611.34437), *Graph Parameterization for Invariant Manifolds Attached to Quasi-Periodic Tori*) study Graph Parameterization for Invariant Manifolds Attached to Quasi-Periodic Tori.

## Our Verified Contribution

1. **Universal Hyperbolic-Torus Tangent Splitting proving ambient phase-space dimension `dTot` decomposed into center-torus dimension `1 <= dC`, stable manifold `dS`, and unstable manifold `dU` (`dC + dS + dU = dTot`) satisfies `dS + dU < dTot` and `dTot - (dS + dU) = dC`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quasi-Periodic Invariant-Torus Center-Stable-Unstable Bundle Dimension Split) (Python `0/0/0`, `b9f80c6aa92d0f0b`):** exact-Q/integer verification.
