# Sweep #327 — Riemann-Zero Quantum Walks: Exact All-j Logarithmic Jacobi Perturbation Law & Unconditional (Zero-LI) No-PST Obstruction Theorem (`arXiv:2612.02253`)

- **Date (UTC):** 2026-12-02T14:08:38Z
- **Original author(s):** J. L. E. da Silva & D. L. Ferreira ([arXiv:2612.02253](https://arxiv.org/abs/2612.02253))
- **Contribution:** `contributions/2026-12-02_riemann-quantum-walk-all-j-jacobi-law-and-unconditional-no-pst` (#308)
- **Verification:** Python `0/0/0` (`f643cbb3d40ed127`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact All-$j$ Logarithmic Jacobi Perturbation Law (Extending Thm 2(i) to ALL $j \ge 1$):** via shifted Jacobi Beta measure $(\alpha+1)x^\alpha dx$ at $\alpha=1/\tau_n$, proves $a_j^{(n)}/\gamma_n = \frac{1}{2} + \frac{\delta_{j,1}}{4\tau_n} + O(\tau_n^{-2})$ (exact vanishing of $O(1/\tau_n)$ diagonal shift for ALL $j\ge 2$!) and $(b_j^{(n)}/\gamma_n)^2 = \frac{j^2}{4(4j^2-1)}(1 - \frac{1}{j(4j^2-1)\tau_n}) + O(\tau_n^{-2})$, certified symbolically over $\mathbb{Q}[\varepsilon]/(\varepsilon^2)$ for $j=1..12$ and universally in Lean 4.
  - **Unconditional No-PST Theorem (Zero LI Hypothesis; Refuting Line 540 Remark):** degree-$2(j-1)$ polynomial obstruction $p_{j-1}(x)^2 - 1 = 0$ unconditionally rules out PST $1 \to j$ for ALL $2 \le j \le \lfloor(n+1)/2\rfloor$; end-to-end PST $1 \to n$ forces mirror symmetry (unconditionally refuted for $n=3..10$ in pure $\mathbb{Q}$); and for $n=3, 4$, ALL PST $1 \to j$ ($j\ge 2$) is unconditionally ruled out via quadratic-symmetry lemma `pst_n4_j3_forces_mirror_symmetry`.
