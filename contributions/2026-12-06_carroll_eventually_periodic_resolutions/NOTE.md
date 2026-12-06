# Cycle #1011 - Sean P. Carroll (arXiv:2510.18748): Eventually Periodic Resolutions and Explicit Matrix Factorizations

- **Source:** arXiv:2510.18748 (*Eventually periodic resolutions with applications to integral group rings*, Sean P. Carroll).
- **Topic:** Explicit construction of eventually $q$-periodic projective resolutions over central quotients $S = R/(x)$ via iterated mapping cones, Shamash higher homotopies, and matrix factorizations, with applications to integral group rings $\mathbb{Z} G$ and Talelli's cohomology periodicity criterion.
- **Key Verified Facts:**
  - Exact polynomial-ring verification in $\mathbb{Z}[u, v]$ confirms explicit matrix factorizations $A B = B A = x I_m$ for $x = u^2 - v^2$ ($2 \times 2$), $x = u^3 - v^3$ ($3 \times 3$), and $x = u^4 - v^4$ ($4 \times 4$).
  - Over $\mathbb{F}_p[u, v]/(x)$ ($p = 5, 7$) at singular/hypersurface points $x(u, v) \equiv 0 \pmod p$, rank-nullity confirms exact $2$-periodicity $\ker(A) = \operatorname{im}(B)$ and $\ker(B) = \operatorname{im}(A)$ ($\operatorname{rank}(A) + \operatorname{rank}(B) = m$).
  - Integral group ring norm-element checks in $\mathbb{Z}[\mathbb{Z}/q\mathbb{Z}]$ confirm $(g - 1) N_G = 0 = N_G (g - 1)$ matching $q$-periodic resolutions and Eisenbud's $\dim(R) + 1$ threshold.
  - 20 Lean 4 theorems verify periodic resolution indices, Eisenbud shift bounds, and exact rank-nullity identities in pure constructive `Nat`.
