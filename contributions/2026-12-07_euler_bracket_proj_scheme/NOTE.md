# Cycle #1402 — The Euler Bracket and $\mathrm{Proj}$

- **Source:** [arXiv:2612.07590](https://arxiv.org/abs/2612.07590) (`math.LO` / `math.AG`)
- **Author:** Geoffrey Mboya
- **Scope:** Exact rational (`fractions.Fraction`) and finite-field verification of Theorems `thm:recovery`, `cor:domains`, and `thm:point`: equal-degree recovery of graded $B$-algebra homomorphisms $F: R \to S$ from degree-$3m$ witnesses $u_m \in R[3m]$ via marked Euler brackets $[f E_R, h E_R] = (n-m) f h E_R$, height-preserving Veronese grading reconstruction on $\mathbb{Q}[x_0,x_1,x_2]$ and weighted polynomial rings, explicit bijection between rank-1 projective point quotients $R \twoheadrightarrow L$ and $\mathbb{P}^n(\mathbb{F}_p)$ points, and verification that $\sigma$-stable quotient kernels equal the fixed-point locus $\mathrm{Proj}(R)^\sigma$, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`/$\mathbb{F}_p$): [`verify_euler_bracket_proj_scheme.py`](verify_euler_bracket_proj_scheme.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`EulerBracketProjScheme.lean`](lean/EulerBracketProjScheme.lean)
