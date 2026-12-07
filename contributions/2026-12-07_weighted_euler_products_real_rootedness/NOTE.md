# Cycle #1357 — Weighted Euler Products and Real-Rootedness

- **Source:** [arXiv:2612.06794](https://arxiv.org/abs/2612.06794) (`math.CO`)
- **Author:** Ethan Torres
- **Scope:** Exact rational (`fractions.Fraction`, zero float) polynomial verification of Proposition `prop:product` ($\mathcal{E}_c(FG)(x) = \sum_{j \ge 0} \frac{[x(x+1)]^j}{j!(c)_j} \varphi^{(j)}(x)\psi^{(j)}(x)$), `eq:EH` numerator identity, and sharp $0 < c \le 1$ nonnegativity transition (`thm:sharp`), plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_weighted_euler_products_real_rootedness.py`](verify_weighted_euler_products_real_rootedness.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`WeightedEulerProductsRealRootedness.lean`](lean/WeightedEulerProductsRealRootedness.lean)
