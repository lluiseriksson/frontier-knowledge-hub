# Refined Index Obstructions for Brauer Classes on Abelian Varieties (arXiv:2605.26407)

- **Author:** Eoin Mackall (UC Santa Cruz), *Refined index obstructions for Brauer classes on an abelian variety*, arXiv:2605.26407 (`math.AG`, `math.KT`, `math.RA`).
- **Core Results:**
  1. **Severi–Brauer & Steenrod Index Obstructions (`Theorem intro: thm`, `Equations intro: polys`, `intro: Steenrod`):** Generalizes de Jong–Perry's topological $B$-field index criterion ($p_i^{B,d}(1, c_1, \dots, c_i) \in H^{2i}(X^{\mathrm{an}}, \mathbb{Z})$ for rational Hodge classes $c_j$) by extracting coherent Severi–Brauer bundles $\mathcal{M}$ on $\mathbf{SB}(\mathcal{A}) \simeq_{\mathrm{top}} \mathbb{P}(E)$ and proving that every resulting integral class $C_i = p_i^{B,d}(1, c_1, \dots, c_i)$ must additionally obey the mod-$2$ Steenrod identities
     $$\mathrm{Sq}^{2l}(C_i) \equiv \sum_{k=0}^l \binom{i - l + k - 1}{k} C_{l-k} C_{i+k} \pmod 2$$
     (and odd-prime reduced power relations $\mathrm{P}^l(C_i)$).
  2. **Stronger Integral Hodge Counterexamples on Abelian Varieties:** Shows algorithmically on complex abelian varieties that the Steenrod-refined polynomial constraints rule out candidate divisors $d$ allowed by de Jong–Perry alone, yielding sharper index lower bounds and new counterexamples to the integral Hodge conjecture.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_mackall_refined_brauer_index.py`) computing `Fraction` Chern-polynomials $p_i^{B,d}(1, c_1, \dots, c_i) = \binom{d}{i} B^i + \sum_{j=1}^i \binom{d-j}{i-j} B^{i-j} c_j$ via exact binomial convolutions, verifying integrality conditions across $d = p^r$ and rational $B$-fields $\frac{1}{p} B_0$, and validating mod-$2$ Steenrod binomial coefficients $\binom{i-l+k-1}{k}$ (specifically $C_i^2 \pmod 2$ at $l = i$).
  - Axiom-free Lean 4.36.0 formalization (`MackallRefinedBrauerIndex.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
