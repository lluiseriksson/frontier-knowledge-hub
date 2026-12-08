# Geometric Presentations of Complex Reflection & Braid Groups (`arXiv:2612.11026`)

- **Paper:** *Geometric presentations of some complex reflection groups and their braid groups* — Francesca Fedele, Bethany Rose Marsh (`math.RT`, `math.GR`, `math.GT`).
- **Core results verified:**
  1. **Structure of $G(d,1,n)$, $G(d,d,n)$, $G(\infty,1,n)$, and $G(\infty,\infty,n)$ (`Section 2`, `Lemma 2.1`):** Verified exact monomial-matrix group law on $[x^{k_1},\dots,x^{k_n}\mid \sigma]$, semidirect decomposition $G(\infty,1,n) = G(\infty,\infty,n) \rtimes \mathbb Z$, and group orders $|G(d,1,n)| = d^n n!$, $|G(d,d,n)| = d^{n-1} n!$.
  2. **Eigenvalue cycle criterion & reflection classification (`Lemma 2.3`, `Lemma 2.5`):** Verified on $n$-cycles that eigenvalues are the $n$-th roots of $x^{\sum k_i}$, eigenvalue $1$ multiplicity equals the count of unit-weight cycles, and every Type I reflection $s(i,j;k)$ has order $2$ while every Type II reflection $s(i;k)$ has exact order $d/\gcd(d,k)$ fixing a codimension-$1$ hyperplane.
- **Artifacts:**
  - Exact cyclotomic monomial-matrix & reflection verifier: [verify_complex_reflection_braid_groups.py](./verify_complex_reflection_braid_groups.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [ComplexReflectionBraidGroups.lean](./lean/ComplexReflectionBraidGroups.lean)
