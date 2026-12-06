# Cycle #1029 - David Baraglia (arXiv:2509.24284): Fourier-Mukai Transform and Real T-Duality in Twisted KR-Theory

- **Source:** arXiv:2509.24284 (*A Fourier--Mukai transform for $KR$-theory*, David Baraglia).
- **Topic:** Defines Real $T$-duality for Real affine torus bundles $(X, \mathcal{G}) \leftrightarrow (\widehat{X}, \widehat{\mathcal{G}})$ equipped with graded Real gerbes, proves existence of Real $T$-duals and that the Real Fourier-Mukai transform $\Phi: KR^j(X, \mathcal{G} \otimes L(V)) \to KR^{j-n}(\widehat{X}, \widehat{\mathcal{G}})$ is an isomorphism (reducing to the $5$ indecomposable Real affine torus classes), and proves parity vanishing/evenness for Real $\mathrm{spin}^c$ Dirac indices.
- **Key Verified Facts:**
  - Exact integer verification of Pin$(n)$ Real $\mathrm{spin}^c$ type $k \in \mathbb{Z}/4\mathbb{Z}$ sign $\sigma_{P'}^2 = (-1)^{\binom{k+1}{2}}$ and $KO$-Bott $8$-periodicity obstructions proving $\operatorname{ind}(D)$ is even when $n \equiv 2k+4 \pmod 8$ and $\operatorname{ind}(D) = 0$ when $n \equiv 2k \pm 2 \pmod 8$.
  - Exact unimodular monodromy duality $(M^{-1})^T$ and Real $T$-dual Chern-class swap over $\mathbb{Z}$ for $2$-torus and $3$-torus bundles.
  - 20 Lean 4 theorems verify $\mathbb{Z}/4\mathbb{Z}$ Pin-type parity, Bott $8$-periodicity congruences, and Real torus duality degree shifts in pure constructive `Nat`.
