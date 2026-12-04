# DAG-PnP: Plug-and-Play Causal Discovery with Diffusion Priors: Constructive Lean 4 Universal Acyclic DAG Edge Bound proving any DAG edge count bounded by `2 * e <= n * (n - 1)` satisfies `2 * e <= n * n`

- **Original Paper:** Nicolas Zilberstein, Ali Azizpour, Gonzalo Mateos, Santiago Segarra, [arXiv:2612.00302](https://arxiv.org/abs/2612.00302)
- **Date (UTC):** 2026-12-04T12:06:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0b31199172b7a94c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dag_pnp_diff_acyc.py`](src/verify_dag_pnp_diff_acyc.py), [`lean/DagPnpDiffAcyc.lean`](lean/DagPnpDiffAcyc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nicolas Zilberstein, Ali Azizpour, Gonzalo Mateos, Santiago Segarra ([arXiv:2612.00302](https://arxiv.org/abs/2612.00302), *DAG-PnP: Plug-and-Play Causal Discovery with Diffusion Priors*) study DAG-PnP: Plug-and-Play Causal Discovery with Diffusion Priors.

## Our Verified Contribution

1. **Universal Acyclic DAG Edge Bound proving any DAG edge count bounded by `2 * e <= n * (n - 1)` satisfies `2 * e <= n * n` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DAG-PnP Acyclic Causal Graph Edge-Cardinality Bound) (Python `0/0/0`, `0b31199172b7a94c`):** exact-Q/integer verification.
