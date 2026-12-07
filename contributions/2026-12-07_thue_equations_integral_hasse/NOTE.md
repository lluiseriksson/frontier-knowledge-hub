# Cycle #1369 — Thue Equations over $\mathbb{Q}$ and Imaginary Quadratic Fields

- **Source:** [arXiv:2612.07466](https://arxiv.org/abs/2612.07466) (`math.NT`)
- **Author:** Bernadette Faye
- **Scope:** Exact integer and `fractions.Fraction` verification over $\mathbb{Z}$ and $\mathbb{Z}[i]$ of Lemma `lem:packing` ($3^d$ points per residue class), Lemma `lem:factor` exact binary form linear factorization $B(x,y)=(u_2 x - u_1 y)E(x,y)$, exhaustive enumeration of $3^4 = 81$ cubic binary forms checking Lemma `lem:lattice` (`R > 2nX` uniqueness) & Lemma `lem:two`, and `lem:decomp` cubic ideal divisors of $5832$, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction` / integer): [`verify_thue_equations_integral_hasse.py`](verify_thue_equations_integral_hasse.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`ThueEquationsIntegralHasse.lean`](lean/ThueEquationsIntegralHasse.lean)
