# Tan Su (arXiv:2511.19904) — Differential KO Characters in Degrees 0 mod 8

- **Source:** [arXiv:2511.19904](https://arxiv.org/abs/2511.19904) (`main.tex`)
- **Author:** Tan Su
- **Domain:** Differential K-Theory, KO-Theory & Spin Index Invariants

## Core Results

1. **Differential KO-Character ($\widehat{KOCH}$) in Degree $0 \bmod 8$ (Abstract & Sections 4–6):**
   Analogously to Sullivan–Simons for complex $K$-theory, the author constructs a complete set of numerical invariants for a real vector bundle $E \to X$ equipped with an orthogonal ($O(r)$) connection $\nabla$, up to Chern–Simons equivalence:
   - $\mathbb{R}/\mathbb{Z}$-valued reduced Atiyah–Patodi–Singer $\eta$-invariants on closed Spin $(4k-1)$-manifolds mapping smoothly $f: M \to X$;
   - $\mathbb{Z}_2$-valued Atiyah–Singer KO-indices $KO^0(M) \to KO^{-(8k+1)}(\mathrm{pt}) \cong \mathbb{Z}_2$ and $KO^{-(8k+2)}(\mathrm{pt}) \cong \mathbb{Z}_2$ on closed Spin $(8k+1)$ and $(8k+2)$-manifolds.
2. **Characteristic Hexagon Isomorphism $\widehat{KO}(X) \cong \widehat{KOCH}(X)$ (Sections 2 & 6):**
   Transfers Freed–Lott's differential $KO$ structured bundles to $\widehat{KOCH}(X)$ via an isomorphism of differential cohomology hexagons, characterizing when differential forms represent the Pontryagin character $Ph(\nabla) = ch(\nabla^{\mathbb{C}})|_{4k}$.
3. **Adiabatic Limit & Pushforward Equivalence (Section 7):**
   For Riemannian submersions $\pi: X \to B$ with $8k$-dimensional Spin fibers, commutativity of the pushforwards $\check{\pi}_!^{\mathrm{an}}$ and $\pi_!$ between $\widehat{KO}$ and $\widehat{KOCH}$ is shown to be equivalent to the Bismut–Cheeger adiabatic limit theorem for $\eta$-invariants.

## Verification Summary

- `verify_su_differential_ko_character_eta.py`: Exact rational (`Fraction`) formal series checks: verifies $Ph(\nabla) = ch(\nabla^{\mathbb{C}})|_{4k}$ (`(e^x + e^{-x})/2` has strictly zero odd-degree coefficients), exact $\widehat{A}(x) = \frac{x/2}{\sinh(x/2)}$ coefficients ($\widehat{A}_0=1, \widehat{A}_1=-1/24, \widehat{A}_2=7/5760$), K3 Spin Dirac index $\widehat{A}(K3) = -(-48)/24 = 2 \in \mathbb{Z}$ and Rochlin congruences, and exact Bott $8$-periodicity $KO^{-n}(\mathrm{pt})$ dimension/torsion matching for the $(4k-1)$ $\eta$-degrees and $(8k+1, 8k+2)$ $\mathbb{Z}_2$-index degrees.
- `SuDifferentialKoCharacterEta.lean`: 20 Lean 4.36.0 theorems formalizing modulo-$8$ Spin manifold dimension congruences ($8k+1, 8k+2, 4k-1$), degree-$4k$ Pontryagin character parity, K3 Rochlin divisibility ($24 \cdot 2 = 48$), and hexagon diagram rank identities (zero bad axioms, zero `omega`).
