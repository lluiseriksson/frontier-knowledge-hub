# Transposed Poisson Algebras: 4 Zero-Axiom Universal Identities (eq:cyc, fourvar, eq:pairs, keyid) & Constructive 2^s-1 Lie-Solvability Sharpness in Lean 4

- **Original Paper:** Farukh Mashurov, [arXiv:2612.02315](https://arxiv.org/abs/2612.02315)
- **Date (UTC):** 2026-12-03T00:04:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a77aff01f819bcc4`), Lean 4.36.0 `8/8` (`0 Classical.choice`, `4` axiom-free)
- **Files:** [`src/verify_transposed_poisson_sharp.py`](src/verify_transposed_poisson_sharp.py), [`lean/TransposedPoissonSharp.lean`](lean/TransposedPoissonSharp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Farukh Mashurov ([arXiv:2612.02315](https://arxiv.org/abs/2612.02315), *Distributive subvariety lattices and Lie-solvability of transposed Poisson algebras*) establishes the fundamental transposed Poisson identities `eq:cyc` (`x[y,z]+y[z,x]+z[x,y]=0`), Lemma `fourvar` (`[xu,yv]+[xv,yu]=2uv[x,y]`), `eq:pairs` (`[xy,zu]=yz[x,u]+yu[x,z]-zu[x,y]`), and Lemma `keyid` (`xy[z,u]=u*t(x,y,z)-z*t(x,y,u)`), classifies multilinear components `P_3(TP)` (Proposition `P3`, `dim = 6`), and proves Theorem `mainideals` (`A^(s)=0 => [A,A]^{2^s-1}=0`, with sharpness witness `K[x]/(x^{2^s-1})` in Example `sharp`).

## Our Verified Contribution

1. **Four Zero-Axiom (`[]`) Universal Equational Proofs (Lean 4):** Over an abstract 2-torsion-free transposed Poisson algebra `TPAlg A`, proves `eq:cyc`, Lemma `fourvar`, `eq:pairs`, and Lemma `keyid` with **zero axioms whatsoever (`[]`)** — not even `propext` or `Quot.sound`.
2. **Constructive Sharpness Algebra `Example sharp` (Lean 4):** Proves the transposed Poisson axiom and Jacobi identity identically on monomials for `[x^i, x^j] = (j-i) x^{i+j}`, proves the exact derived-series exponent recurrence `derivedExp k + 1 = 2^k`, and proves sharpness `[A,A]^{2^s-2} != 0` vs `A^{(s)} = 0` for ALL `s >= 2`.
3. **Exact Polynomial Algebra & `P_3(TP)` Rank Audit (Python `0/0/0`):** Audits all identities across `432` non-monomial quadruples in `Q[x,y]/(x^5,y^5)` (`D = x d/dx + 2y d/dy`), checks explicit derived-ideal generation for `s = 2..6` (`N = 3, 7, 15, 31, 63`), and verifies `dim_Q P_3(TP) = 6 = 1 + 3 + 2`.
