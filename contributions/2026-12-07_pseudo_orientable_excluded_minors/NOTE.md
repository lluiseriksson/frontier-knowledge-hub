# Cycle #1367 — Excluded Minors for Pseudo-Orientable Ribbon Graphs

- **Source:** [arXiv:2612.07362](https://arxiv.org/abs/2612.07362) (`math.CO`)
- **Author:** Qingying Deng
- **Scope:** Complete computational verification of all **17 ordinary excluded minors** in Appendix `app:catalog` (`ordinary-obstruction-catalog.tex`): exact $2^n$ flag-colouring defect minimization (`lem:defects`, proving $d(G) = 4$ on every minor and $d(G - e) \le 2$ on every 1-edge deletion), exact $\mathbb{F}_2^n$ prefix-parity $t \notin D(w)$ checks (`thm:prefix`) across all $7$ single-vertex bouquets, and vertex-switching invariance, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer): [`verify_pseudo_orientable_excluded_minors.py`](verify_pseudo_orientable_excluded_minors.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`PseudoOrientableExcludedMinors.lean`](lean/PseudoOrientableExcludedMinors.lean)
