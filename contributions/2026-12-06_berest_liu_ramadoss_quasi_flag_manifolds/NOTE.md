# Cycle #1032 - Berest-Liu-Ramadoss (arXiv:2509.23521): Quasi-Flag Manifolds, Moment Graphs, and Equivariant Quasi-Invariants

- **Source:** arXiv:2509.23521 (*Quasi-flag manifolds and moment graphs*, Yuri Berest, Yun Liu & Ajay C. Ramadoss).
- **Topic:** Constructs $m$-quasi-flag manifolds $F_m(G, T)$ realizing the algebra $Q_k(W)$ of $k$-quasi-invariant polynomials of the Weyl group $W$ ($k = m/2$ or $(m+1)/2$) as $H^*_G(F_m, \mathbb{C})$, proves Borel double-coinvariant and GKM moment-graph presentations showing $H^*_T(F_m, \mathbb{Q})$ is free over $H^*(BT, \mathbb{Q})$, equips them with nil-Hecke and Cherednik DAHA actions, and generalizes Borel's isomorphism theorem $H^*_G(F_m, \mathbb{Q})^W \cong H^*(BG, \mathbb{Q})$.
- **Key Verified Facts:**
  - Exact multivariate integer polynomial verification of $S_2$ and $S_3$ $k$-quasi-invariant divisibility conditions $(x_i - x_j)^{2k} \mid (f - s_{ij}(f))$ ($k \in \{1, 2, 3\}$), confirming closure of $Q_k(W)$ under multiplication and Weyl-invariance recovery $Q_k(W)^W = \mathbb{Q}[\mathfrak{h}]^W$.
  - Exact GKM moment-graph edge/vertex valence checks on the $S_3$ Bruhat graph ($6$ vertices, $9$ reflection edges, degree $3$) and nil-Hecke Demazure divided-difference annihilation identities.
  - 20 Lean 4 theorems verify quasi-invariant multiplicity parity $m \mapsto \lceil m/2 \rceil$, Weyl Bruhat order sizes, and GKM moment-graph degrees in pure constructive `Nat`.
