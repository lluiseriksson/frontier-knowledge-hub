# Cycle #1370 — Maximal Multipoint Seshadri Constants and Non-Polyhedral Nef Cones

- **Source:** [arXiv:2612.07738](https://arxiv.org/abs/2612.07738) (`math.AG`)
- **Authors:** Antonio Laface, Luca Ugaglia
- **Scope:** Exact rational and integer verification of Lemma `lem:flag` Okounkov-body volume scaling invariance $P_0 = \Delta(1/q, \dots, 1/q, q^{n-1} L^n)$ across $n \in [2,8]$, Lemma `lem:unimodular` $\mathrm{GL}_3(\mathbb{Z})$ move preservation, exact $3$-fold polyhedrality thresholds ($r \le 8$ for $\mathrm{Bl}_r(\mathbb{P}^3)$ and $r \le 6$ for $\mathrm{Bl}_r((\mathbb{P}^1)^3)$ via $(-K)^3$), and Nagata–Seshadri bounds, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction` / integer): [`verify_maximal_seshadri_nef_cones.py`](verify_maximal_seshadri_nef_cones.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`MaximalSeshadriNefCones.lean`](lean/MaximalSeshadriNefCones.lean)
