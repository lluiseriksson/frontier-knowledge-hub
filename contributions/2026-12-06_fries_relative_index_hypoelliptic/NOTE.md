# Magnus Fries (arXiv:2511.06375) — The Relative Index Theorem and a Characterization of Fredholm Operators

- **Source:** [arXiv:2511.06375](https://arxiv.org/abs/2511.06375) (`manuscript.tex`)
- **Author:** Magnus Fries (Centre for Mathematical Sciences, Lund University)
- **Domain:** Index Theory, Hypoelliptic Operators & Unbounded KK-Theory

## Core Results

1. **KK-Free General Relative Index Theorem (Sections 1–4):**
   Fries proves the Gromov–Lawson–Bunke relative index theorem on non-compact manifolds $M_{11} = V_1 \cup_U W_1$, $M_{22} = V_2 \cup_U W_2$, $M_{12} = V_1 \cup_U W_2$, $M_{21} = V_2 \cup_U W_1$ directly without Kasparov $KK$-theory and extends it to hypoelliptic differential operators of arbitrary order in the Heisenberg pseudodifferential calculus on filtered/Carnot manifolds:
   $$\mathrm{ind}(D_{11}) + \mathrm{ind}(D_{22}) = \mathrm{ind}(D_{12}) + \mathrm{ind}(D_{21}).$$
2. **Invertibility at Infinity $\iff$ Fredholmness & General Persson's Lemma:**
   Proves that the Gromov–Lawson / Bunke / Ballmann–Bär invertibility-at-infinity condition (existence of $f \in C_c^\infty(M)$ such that $f + D^\dagger D$ is invertible) and coercivity at infinity are both *necessary and sufficient* for left-Fredholmness, yielding a generalized Persson essential-spectrum theorem and connecting directly to Wahl's truly unbounded Kasparov modules (assuming Fredholmness instead of compact resolvent).

## Verification Summary

- `verify_fries_relative_index_hypoelliptic.py`: Exact rational (`Fraction`) finite-dimensional Fredholm gluing & Bochner–Lichnerowicz positivity checks: constructs exact shifted-block Fredholm models over finite truncated subspaces demonstrating $\mathrm{ind}(D_{11}) + \mathrm{ind}(D_{22}) = \mathrm{ind}(D_{12}) + \mathrm{ind}(D_{21})$ via $\ker - \mathrm{coker}$, AND verifies Persson / invertibility-at-infinity equivalence via exact Sylvester leading-principal-minor Cholesky positivity of $B^T B + V + f$ when $V \ge \epsilon > 0$ outside a compact subset $K$ even when $V < 0$ inside $K$.
- `FriesRelativeIndexHypoelliptic.lean`: 20 Lean 4.36.0 theorems formalizing Gromov–Lawson–Bunke relative index additivity, kernel/cokernel dimension exactness, Carnot filtered manifold Heisenberg order bounds, and compact-support spectral shifts (zero bad axioms, zero `omega`).
