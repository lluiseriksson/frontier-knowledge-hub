# Counterexample-Aware Influence Routing for Budgeted LLM Reasoning: Constructive Lean 4 Universal Counterexample-Pruning Compute Bound proving pruning `bCex >= 1` falsified reasoning paths (`bRun + bCex = bTot`) strictly lowers token spend `bRun * tPath < bTot * tPath` for `tPath >= 1`

- **Original Paper:** Yi Zhang, Qiang Song, Cheying Li, Rui Xu, Lele Zhao, Jie Wang, [arXiv:2612.05356](https://arxiv.org/abs/2612.05356)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1b1ff5be43c0254a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cex_infl_route.py`](src/verify_cex_infl_route.py), [`lean/CexInflRoute.lean`](lean/CexInflRoute.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yi Zhang, Qiang Song, Cheying Li, Rui Xu, Lele Zhao, Jie Wang ([arXiv:2612.05356](https://arxiv.org/abs/2612.05356), *Counterexample-Aware Influence Routing for Budgeted LLM Reasoning*) study Counterexample-Aware Influence Routing for Budgeted LLM Reasoning.

## Our Verified Contribution

1. **Universal Counterexample-Pruning Compute Bound proving pruning `bCex >= 1` falsified reasoning paths (`bRun + bCex = bTot`) strictly lowers token spend `bRun * tPath < bTot * tPath` for `tPath >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Counterexample-Aware Influence Routing Budgeted-Reasoning Branch-Pruning Bound) (Python `0/0/0`, `1b1ff5be43c0254a`):** exact-Q/integer verification.
