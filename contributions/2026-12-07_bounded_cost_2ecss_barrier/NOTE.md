# Cycle #1371 — Breaking the Factor-Two Barrier for Bounded-Cost Weighted $2$-ECSS

- **Source:** [arXiv:2612.07810](https://arxiv.org/abs/2612.07810) (`cs.DS`)
- **Authors:** Felix Hommelsheim, Joel Kollenberg
- **Scope:** Exact `fractions.Fraction` verification of the cut-LP identities (`thm:sparsity` $|E_{(0,1)}| \le 2n - 1$, `eq:xE-decomp`, `lem:deviation-count`), exhausted cut characterization `lem:bad-cuts` & uncrossability `lem:mincuts-uncrossable` over all $2^{|V|}$ cuts of prism and Petersen fractional instances, and exact Algorithm A / Algorithm B ratio balancing $2 - \frac{1}{5M+3} < 2$, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_bounded_cost_2ecss_barrier.py`](verify_bounded_cost_2ecss_barrier.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`BoundedCost2EcssBarrier.lean`](lean/BoundedCost2EcssBarrier.lean)
