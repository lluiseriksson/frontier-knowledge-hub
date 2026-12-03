# Sweep #2419 — Monomial Linear Type, Rees Equations & Sharp Minimal-Delay Family $I_d$ (`arXiv:2611.38752`)

- **Source:** Neeraj Kumar, *Linear type and Rees equations of monomial ideals*, `arXiv:2611.38752` (`math.AC`).
- **Contribution:** [`contributions/2026-12-03_monomial_linear_type_rees_equations/NOTE.md`](../contributions/2026-12-03_monomial_linear_type_rees_equations/NOTE.md) (Contrib #2350, `OPP-2026-12-03-2442`, `LEM-2026-12-03-333315615`).
- **Key New Results:**
  1. **Sharp First-Nonlinear-Degree Family $I_d$ ($r = d+1$ generators, all $d \ge 3$):** Proved over any field $K$ that $I_d = (x_1^2 \prod_{k \ne 1,2} x_k, \dots, x_d^2 \prod_{k \ne d,1} x_k, x_1\cdots x_d)$ satisfies $E_s(I_d) = 0$ for all $s \ge 2, s \ne d$, $E_d(I_d) \cong (S/\mathfrak{m})(-(d,\dots,d))$, $J(I_d) = PJ_1 + (t_1\cdots t_d - t_{d+1}^d)$ (indispensable), $\min\{s \ge 2 : E_s \ne 0\} = \mathrm{rt}(I_d) = d = r-1$ — extending Theorem 3.1 ($r=3 \Rightarrow s=2$) to all $r \ge 4$ with $d-1$ fewer generators than the squarefree $2d$ lower bound.
  2. **Strengthening of Remark 4.10(iii):** Exhaustive pure-stdlib bitmask fiber-graph search over all `52` singles (`4` patches) and `1,128` pairs (`44` killing $Q_C$) proves **all `44/44` pairs already fail in degree $s = 2$** ($E_2 \ne 0$).
  3. **Positive Remark 3.12 Witness ($r=4, \mathrm{ht}(I')=3$):** $I' = (x_1 x_4, x_2 x_4, x_3, x_1 x_2)$ is of linear type with explicit $d$-sequence.
- **Verification:** Python `-W error` `ALL PASS` (`259 ms`, SHA-256 `6dc8827bad34dddbd28f111046b3e255e15ef8f840261ebff33da8e55e9924a5`), Lean 4.36.0 `20/20` constructive (`0 sorry`, `0 warnings`, `0 Classical.choice`).
