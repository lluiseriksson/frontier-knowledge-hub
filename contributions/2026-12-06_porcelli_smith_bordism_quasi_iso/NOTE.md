# Cycle #1034 - Noah Porcelli & Ivan Smith (arXiv:2509.21587): Bordism from Quasi-Isomorphism in Spectral Fukaya Categories

- **Source:** arXiv:2509.21587 (*Bordism from quasi-isomorphism*, Noah Porcelli & Ivan Smith).
- **Topic:** Resolves the bordism constraints on closed exact Lagrangians quasi-isomorphic over $\mathbb{Z}$ inside a graded Liouville domain $X$: for a commutative tangential pair $\Psi = (\Theta \to \Phi)$ over $(BO \to BU)$ with Thom spectrum $R$, if $L$ and $K$ lift to $\mathscr{F}(X; \Psi)$ and are $\mathbb{Z}$-quasi-isomorphic, there exists a rank-$1$ spectral local system $\xi: L \to BGL_1(R)$ making $(L, \xi) \simeq K$ in $\mathscr{F}(X; \Psi)$; if only $K$ lifts when $X$ is polarised, $L \to B^2 GL_1(R)$ is nullhomotopic.
- **Key Verified Facts:**
  - Exact $\mathbb{F}_2$ polynomial Whitney-sum and Stiefel-Whitney characteristic class verification ($w(E \oplus F) = w(E) w(F) \pmod 2$) across tangential structures (oriented $w_1=0$, $\mathrm{Spin}$ $w_1=w_2=0$, stably framed) governing bordism invariants of $R_*$-orientable Lagrangians.
  - Exact Morse-handle cell induction check for handle-attachment obstruction pairs (extending local system + extending quasi-isomorphism via Euler-characteristic stabilization $\chi(L) = \sum (-1)^k c_k$).
  - 20 Lean 4 theorems verify handle-index Euler bounds, delooped $B^2 GL_1(R)$ shifts, and Whitney Stiefel degree arithmetic in pure constructive `Nat`.
