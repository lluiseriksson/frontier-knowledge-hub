# Cycle #1355 — Nonexistence of Candidate Comparison Methods for Counterfeit Coin Problems

- **Source:** [arXiv:2612.06862](https://arxiv.org/abs/2612.06862) (`cs.DM` / `cs.DS`)
- **Authors:** Takehiro Tokuda, Yoshimichi Watanabe
- **Scope:** Exact integer verification of Lemmas 1–4 weighing-tree inequalities ($3^{k-1}-3 < 2n \le 3^k-3$, later unclassified $3^{t-1} < 2m \le 3^t$, genuine-coin padding $\alpha+\beta \le n-m$) across all $n \in [3, 120]$ and sharp boundaries $n=(3^k-3)/2$, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer): [`verify_counterfeit_coin_minimum_weighings.py`](verify_counterfeit_coin_minimum_weighings.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`CounterfeitCoinMinimumWeighings.lean`](lean/CounterfeitCoinMinimumWeighings.lean)
