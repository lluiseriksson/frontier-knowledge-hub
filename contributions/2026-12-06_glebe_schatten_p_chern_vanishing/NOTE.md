# Cycle #1026 - Forrest Glebe (arXiv:2509.25869): Vanishing of Topological Chern Obstructions in Unnormalized Schatten p-Norms

- **Source:** arXiv:2509.25869 (*Vanishing of Topological Invariants For Unnormalized Schatten $p$ multiplicative Maps*, Forrest Glebe).
- **Topic:** Proof that for unnormalized Schatten $p$-norm asymptotically multiplicative unitary maps $\rho_n: \Gamma \to U(m_n)$ ($k \ge p$), the rational Chern character of the associated Phillips-Stone vector bundle satisfies $\operatorname{ch}_k(E_{\rho_n}^Y) = 0$ for large $n$, explaining why even cohomology $H^{2k}(\Gamma; \mathbb{Q})$ does not obstruct Frobenius stability ($p = 2$) or unnormalized $p$-norm stability when $k \ge p$, and deriving the dimension-growth bound $m_n = N n^k \implies \varepsilon/n$ failure.
- **Key Verified Facts:**
  - Exact rational Schatten $p$-norm vs operator-norm scaling verification for discrete Heisenberg / noncommutative torus unitary pairs $(U_n, V_n) \in U(n)$ ($n \in [4, 24]$) and tensor powers $U(N n^k)$, proving exact separation between $p > k$ ($N n^{k-p} \to 0$) and $k \ge p$ ($N n^{k-p} \ge N$).
  - Exact matrix commutator / cocycle curvature-form vanishing check over $\mathbb{Z}[\zeta_N]$ trace moments $\mathrm{Tr}((M^* M)^{p/2})$ at even exponents $p = 2, 4, 6$.
  - 20 Lean 4 theorems verify Chern degree parity $2k$, Schatten threshold $p \le k$, and matrix dimension growth bounds $N n^k$ in pure constructive `Nat`.
