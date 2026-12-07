# Cycle #1360 — Counterexamples to the Alon–Friedland–Kalai Conjecture

- **Source:** [arXiv:2612.06621](https://arxiv.org/abs/2612.06621) (`math.CO`)
- **Author:** Bo Ning
- **Scope:** Exact $(\mathbb{Z}/6\mathbb{Z})^{15}$ dynamic-programming proof that the explicit $76$-term sequence $S$ (and its automorphism image $S'$) is zero-sumfree, exact verification of Table `tab:term-weights`, Theorem `thm:examples` excess $e(G) - 5v(G) = t - 5 > 0$ for $t \ge 6$ (`265` vertices, `1326` edges for the multigraph), and `eq:count` tree-gadget bounds, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer): [`verify_alon_friedland_kalai_counterexamples.py`](verify_alon_friedland_kalai_counterexamples.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`AlonFriedlandKalaiCounterexamples.lean`](lean/AlonFriedlandKalaiCounterexamples.lean)
