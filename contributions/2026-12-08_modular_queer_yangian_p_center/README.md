# The $p$-Center of the Modular Queer Yangian $\mathrm{Y}(\mathfrak q_1)$ (`arXiv:2612.10958`)

- **Paper:** *The $p$-center of the modular queer Yangian $\mathrm{Y}(\mathfrak q_1)$* — Hao Chang, Ruiying Hou (`math.RT`, `math.QA`).
- **Core results verified:**
  1. **Twisted current Lie superalgebra $\mathfrak g$ (`Section 2.1`):** For odd prime $p > 2$ over $\mathbb F_p$, the $\pi$-fixed twisted subalgebra $\mathfrak g = \{x(t)\in\mathfrak{gl}_{1|1}[t] : \pi(x(t)) = x(-t)\}$ has basis $\{a_{m,\pm}, b_{n,\pm}\}$ satisfying exact supercommutators $[a_{s,-}, b_{n,+}] = -2b_{s+n,-}$, $[a_{s,-}, a_{m,-}] = 2a_{s+m,+}$, $[a_{s,-}, b_{n,-}] = 0$, $[b_{s,+}, b_{n,-}] = 2a_{s+n-1,-}$, and central $\{a_{m,+}\}_{m\ge 0}$.
  2. **Restricted $p$-map & $p$-center $Z_p(\mathfrak g)$ (`Section 2.1`):** Verified exact $p$-map indices $a_{m,+}^{[p]} = a_{mp,+}$, $b_{n,+}^{[p]} = b_{np - (p-1)/2,+}$ ($n' \ge 1$ for all $n \ge 1$, odd $p \ge 3$), degree grading ($2m+1$ vs $2n$), and restricted super-Jacobi identities over $\mathbb F_p$.
  3. **RTT $p$-central generating series (`Section 1` & `Section 3`):** Verified exact $\mathbb F_p[u]$ Artin–Schreier polynomial identity $\prod_{k=0}^{p-1}(u - k) = u^p - u \pmod p$ underlying $b(u) = a(u)a(u-1)\cdots a(u-p+1)$.
- **Artifacts:**
  - Exact $\mathbb F_p$ Lie superalgebra & polynomial verifier: [verify_modular_queer_yangian_p_center.py](./verify_modular_queer_yangian_p_center.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [ModularQueerYangianPCenter.lean](./lean/ModularQueerYangianPCenter.lean)
