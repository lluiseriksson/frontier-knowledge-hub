# Addition-Chain Doubling Stabilization & String Assembly Transfer (`arXiv:2611.37265`)

- **Paper:** Piotr Masierak, *Effective Stabilization of Shortest Addition Chains under Repeated Doubling* (`arXiv:2611.37265`).
- **Core Mechanisms:**
  1. **Normalized Doubling Excess & Two-Path Max-Flow Horizon (`Theorem as:paths10`):**
     For $b_{n,q}(t) = F_q(2^t n) - t$ above $m = \lambda(n)$, first attainment with $f$ non-doublings and carry budget $c = m + a - (q - 1) - f$ yields two unary-gate-disjoint dependency paths, giving
     $$t \le c - 2\min(v, c) + 2\bigl(L - P_c(n)\bigr), \qquad P_c(n) \le L \le q 2^f, \qquad n 2^{f+q} \le q 2^{m+a} J_{f+3},$$
     where $J_0=0, J_1=1, J_{j+2}=J_{j+1}+J_j$ satisfies the exact block composition identity $2J_{b+c+3} - J_{b+3}J_{c+3} = J_b J_c$.
  2. **Scalar Doubling Stabilization Witnesses:**
     - $n = 191$ ($\lambda(191)=7$, $w(191)=7$, $\ell(191)=11$, $\ell(382)=11$): stopping bound $H(191, 4) = 33(7 + 65535) + 65535 = 2\,228\,421$, exact stabilization index $K(191)=1$.
     - $n = 12623$ ($\lambda(3\cdot 12623)=15$, $w(37869)=10$): multiplier bound $b_{12623}(t) \ge 15+4-2=17$ attained by lengths $(18,19,20,20)$ at $t=0,1,2,3$, certifying $K(12623)=3$.
  3. **Sharp Entry into Level Four (`Theorem dmain:sharp`):**
     Under small-step completeness, $s(2^{k-1}m) > 4$ and $s(2^k m) = 4$ enforces $k \le \lambda(m) - 8$, with equality realized on two infinite disjoint families:
     - $m = 83 \cdot 2^{k+2} + 71$ ($k \ge 9$, $w(m)=8$, e.g. $k=9 \implies m = 170055$),
     - $m = 1157 \cdot 2^{k-2} + 67$ ($k=13$ or $k \ge 18$, $w(m)=7$),
     together with full optimal lengths $\ell(2^t m) = k + t + 13$ ($0 \le t < k$) and $k + t + 12$ ($t \ge k$).
  4. **Transfer to String Assembly Index (`Corollary bridge:ladder`, `Corollary v13:fixed-composition`):**
     For $M(\mathbf{n}) = q - 1 + L(\{n_1,\dots,n_q\})$, dyadic ladders $\{n, 2^h n\} \subseteq T \subseteq \{n, 2n, \dots, 2^h n\}$ satisfy $M(\mathbf{n}) = q - 1 + h + \ell(n)$ (e.g., $P^{2^8 \cdot 170055}$ and $P^{2^9 \cdot 170055}$ of lengths $304\,738\,560$ and $609\,477\,120$ both have assembly index $34$), while general compositions grow linearly in block penalty $\Delta_{(7,191)}(t) = t + 4$ ($t \ge 1$).
- **Artifacts:**
  - Exact integer verifier: `verify_addition_chain_doubling_horizon.py`
  - Zero-axiom Lean 4 formalization: `AdditionChainDoublingHorizon.lean`
