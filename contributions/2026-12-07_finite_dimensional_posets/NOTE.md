# Cycle #1366 — Finite-Dimensional Posets

- **Source:** [arXiv:2612.07407](https://arxiv.org/abs/2612.07407) (`math.CO`)
- **Author:** Efe A. Ok
- **Scope:** Exact finite-poset verification of Theorem 7 ($\dim(X) \le m\binom{m}{2}(k+2)$ for $m = \mathrm{height}_{\parallel}(X) \ge 2$, $\dim(X) \le 2$ for $m = 1$) across chains, weak orders, Boolean diamond $B_2$, disjoint chain sums $C_3 + C_2$, and crowns $S_3, S_4$, checking exact incomparability transitivity at $m=1$, exact principal final segment widths, and exact Dushnik–Miller realizer search, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer): [`verify_finite_dimensional_posets.py`](verify_finite_dimensional_posets.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`FiniteDimensionalPosets.lean`](lean/FiniteDimensionalPosets.lean)
