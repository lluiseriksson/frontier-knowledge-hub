# Membership Undecidability in Pentagon & Cycle RAAGs (`arXiv:2611.37215`)

- **Paper:** Ilya Kazachkov (Ikerbasque / UPV/EHU), *The membership problem for right-angled Artin groups and mapping class groups* (`arXiv:2611.37215`).
- **Core Results Formalized:**
  1. **Two-Counter Progression-Rule Reduction (`sec:progression-graphs`, `prop:arithmetic`, `lem:sink`):**
     Deterministic two-counter machine configurations $(s, u, v)$ injectively encode via $E(s, u, v) = M 2^u 3^v + s$, with disjoint progression rules (`Add(1)`: $s + Mk \to s' + 2Mk$; `Sub(1)` ($u>0$): $s + 2Mk \to s' + Mk$; `u=0`: $M+s+2Mk \to M+s'+2Mk$; `Add(2)`: $s+Mk \to s'+3Mk$; `Sub(2)` ($v>0$): $s+3Mk \to s'+Mk$; `v=0`: $M\rho+s+3Mk \to M\rho+s'+3Mk$, $\rho\in\{1,2\}$).
  2. **Path-RAAG Double-Coset & Pentagon Centralizer Transfer (`thm:path-raag-product-membership`, `prop:transfer`, `prop:terminal-freeness`, `thm:main`):**
     Constructing the $r+1$-cylinder special square complex $Y \to X(P)$ for $P = \langle a,b,c,d \mid [a,b]=[b,c]=[c,d]\rangle$ with $z_i = a^i (b^{p_i} c^{-q_i}) a^{-i}$ and $w_j = a^j (b^{\alpha_j} c^{-\beta_j}) d^{-j}$ turns progression connectivity $n \sim_{\calR} m$ into $U b^n L = U b^m L$ ($L = \langle a, d \rangle$). Conjugating by $b^{-t}$ yields a free subgroup $U_t$ with $U_t \cap L = \{1\}$ and $H = U_t * \langle e \rangle \le G(C_5)$ free of rank $2r+2$ such that $b^{-k} e b^k \in H \iff b^{-k} \in U_t L$ (undecidable).
  3. **Coherence & Mapping Class Group Dichotomies (`sec:longer-cycles`, `thm:orientable-surface-membership`, `thm:nonorientable-surface-membership`):**
     Extends to $N$-cycles ($N \ge 5$, chain of $s+1$ cylinders, $s = N-5$) proving RAAG membership decidability iff $\Gamma$ is chordal ($C_m$-free, $m \ge 4$, i.e. coherent). Yields exact surface complexity thresholds: $\sigma(S) = 3g - 3 + p \le 1$ (orientable) and $(g=1,p\le 3) \lor (g=2,p\le 2) \lor (3,0)$ (nonorientable).
- **Artifacts:**
  - Exact rational/integer verifier: `verify_raag_pentagon_membership_undecidable.py`
  - Zero-axiom Lean 4 formalization: `RaagPentagonMembershipUndecidable.lean`
