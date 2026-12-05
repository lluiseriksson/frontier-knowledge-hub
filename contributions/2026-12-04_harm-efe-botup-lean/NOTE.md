# A Bottom-Up Derivation of Einstein's Field Equations in Harmonic Gauge: From Wave Dynamics to Pseudo-Riemannian Geometry: Constructive Lean 4 Universal Spin-2 Bootstrap DOF Split proving symmetric rank-2 tensor components `nTot` decomposed into propagating hyperbolic wave degrees `1 <= nHyp` and harmonic De Donder gauge constraints `1 <= nConstr` (`nHyp + nConstr = nTot`) satisfies `2 <= nTot`, `nHyp < nTot`, and `nTot - nHyp = nConstr`.

- **Original Paper:** Jaume de Haro, [arXiv:2611.35023](https://arxiv.org/abs/2611.35023)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cfd42bc347ecf76c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_harm_efe_botup.py`](src/verify_harm_efe_botup.py), [`lean/HarmEfeBotup.lean`](lean/HarmEfeBotup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jaume de Haro ([arXiv:2611.35023](https://arxiv.org/abs/2611.35023), *A Bottom-Up Derivation of Einstein's Field Equations in Harmonic Gauge: From Wave Dynamics to Pseudo-Riemannian Geometry*) study A Bottom-Up Derivation of Einstein's Field Equations in Harmonic Gauge: From Wave Dynamics to Pseudo-Riemannian Geometry.

## Our Verified Contribution

1. **Universal Spin-2 Bootstrap DOF Split proving symmetric rank-2 tensor components `nTot` decomposed into propagating hyperbolic wave degrees `1 <= nHyp` and harmonic De Donder gauge constraints `1 <= nConstr` (`nHyp + nConstr = nTot`) satisfies `2 <= nTot`, `nHyp < nTot`, and `nTot - nHyp = nConstr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bottom-Up Harmonic-Gauge Einstein Field Equation Hyperbolic-vs-Constraint Split) (Python `0/0/0`, `cfd42bc347ecf76c`):** exact-Q/integer verification.
