# Cycle #1363 — A Degree-Three Bound for Rank-Two Symmetrizable Nahm Sums

- **Source:** [arXiv:2612.06545](https://arxiv.org/abs/2612.06545) (`math.NT`)
- **Author:** Cetin Hakimoglu-Brown
- **Scope:** Exact rational (`fractions.Fraction`) and quotient-ring $\mathbb{Q}[z]/(P(z))$ verification of the $7$-adic orbit invariance $\{m, 1/m, -m, -1/m\} \bmod 7 = \{2,3,4,5\}$, rational Table `tab:m3` points $(3/4, 8/9)$ and $(1/4, 1/9)$, cubic $\mathbb{Q}(\zeta_9)^+$ Nahm points over $\mathbb{Q}[z]/(z^3-6z^2+3z+1)$ and $\mathbb{Q}[z]/(z^3+3z^2-6z+1)$, $m=4$ $\mathbb{Q}(\sqrt{2})$ solution, $m=1$ degree-$4$ benchmark, and $7\times 7=49$ decoupled pairs (`thm:main345`), plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction` + quotient rings): [`verify_rank_two_symmetrizable_nahm_sums.py`](verify_rank_two_symmetrizable_nahm_sums.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`RankTwoSymmetrizableNahmSums.lean`](lean/RankTwoSymmetrizableNahmSums.lean)
