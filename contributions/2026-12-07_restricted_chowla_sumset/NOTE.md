# Cycle #1351 — A Restricted Sumset Analogue of Chowla's Theorem

- **Source:** [arXiv:2612.06904](https://arxiv.org/abs/2612.06904) (`math.NT` / `math.CO`)
- **Author:** Yujie Wang
- **Scope:** Exhaustive finite-group verification of Chowla's theorem, prime restricted sumset bound $|A \mathbin{\widehat{+}} B| \ge \min(p, |A| + |B| - 2)$, composite bound $|A \mathbin{\widehat{+}} B| \ge \min(m, |A| + |B| - 2 - \varepsilon(B))$, sharp $\varepsilon(B) = 1$ witness $\{0, 1, 5\} \subseteq \mathbb{Z}_8$, Kneser stabilizer inequality, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, zero float): [`verify_restricted_chowla_sumset.py`](verify_restricted_chowla_sumset.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`RestrictedChowlaSumset.lean`](lean/RestrictedChowlaSumset.lean)
