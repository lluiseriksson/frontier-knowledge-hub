# Cycle #1020 - Calaque-Ronchi (arXiv:2510.04625): Shifted Symplectic Geometry by Examples

- **Source:** arXiv:2510.04625 (*Shifted Symplectic Geometry by Examples*, Damien Calaque & Stefano Ronchi).
- **Topic:** Concrete, bottom-up construction of $n$-shifted symplectic and Lagrangian structures across cochain complexes ($n = -2d$ classification splitting into $\mathrm{Sym}^2$ for odd $d$ and $\wedge^2$ for even $d$), derived critical loci ($-1$-shifted), Xu's quasi-symplectic groupoids ($+1$-shifted), twisted Courant algebroids ($+2$-shifted), and AKSZ mapping stacks.
- **Key Verified Facts:**
  - Exact rational cochain complex verification over $\mathbb{Q}$ (`Fraction`, zero float) of $2$-term complexes $V = (W_0 \xrightarrow{d} W_1)$ carrying non-degenerate closed $(-1)$-shifted symplectic forms ($\omega(d u, v) + \omega(u, d v) = 0$ and cohomology duality $\dim H^0(V) = \dim H^1(V)$).
  - Exact verification of derived Lagrangian null-homotopy complexes $L \to V \xrightarrow{\omega^\flat} V^*[n] \to L^*$ and cohomological long-exact-sequence Euler characteristic invariance $\chi(L) + (-1)^{n+1} \chi(L^*) = \chi(V)$.
  - 20 Lean 4 theorems verify cochain degree shifts $V[n]^k = V^{k+n}$, one-term parity shifts $n = -2d$, and cohomology rank-nullity identities in pure constructive `Nat`.
