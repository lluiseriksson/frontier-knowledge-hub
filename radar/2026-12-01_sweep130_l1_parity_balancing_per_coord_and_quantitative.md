# Radar Sweep #130 — Parity Balancing of $\ell_1$ Unit Vectors (`arXiv:2611.38749`)

- **Date:** 2026-12-01
- **Source:** Chunyin Zhao & Muwen Li, *"Parity Balancing of $\ell_1$ Unit Vectors"* (`arXiv:2611.38749`, `math.CO` / `math.MG`)
- **Opportunity ID:** `OPP-2026-12-01-152`
- **Contribution:** [`contributions/2026-12-01_l1_parity_balancing_per_coord_and_quantitative/NOTE.md`](../contributions/2026-12-01_l1_parity_balancing_per_coord_and_quantitative/NOTE.md)
- **Status:** **PROVED, VERIFIED & FORMALIZED** (exact zero-float Python `OVERALL: ALL PASS`, SHA-256 `a80eb50ad0edce6eeb18528dca968fa5b61885648181ceeb5899b61b3b600b65`; Lean 4.36.0 `8/8` theorems, `1/8` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1.28s` — **326/326 unbroken streak!**)

## Key Unconditional Strengthenings & Algebraic Simplifications

1. **Master Per-Coordinate Parity Obstruction Theorem (Strictly Strengthening `Theorem 1.1` to ALL $n \ge 1$ & Extending Section 5 to $n \equiv d \pmod 2$):** Proves that if $\|V\varepsilon\|_1 > d - 1$ for all $\varepsilon \in \{\pm 1\}^n$, then every $v_i$ has a unique dominant coordinate $\rho(v_i) \in [d]$ AND every class $S_r = \{i : \rho(v_i) = r\}$ has **ODD** size $m_r \equiv 1 \pmod 2$ (via per-coordinate invariance $P_r(x') = P_r(x)$). Recovers `Theorem 1.1` in 1 line, extends $\|V\varepsilon\|_1 \le d - 1$ to even-parity instances with any non-dominant vector or any even class $S_{r_0}$, and generalizes the $O(nd^2)/O(nd^{(\omega+1)/2}+d^\omega)$ algorithm using $\one_{S_{r_0}}^T z = 0$.
2. **Exact Sharp Quantitative $\mu$-Interpolation for ALL $n \ge 1, d \ge 2$:** With $\mu = \min_i \|v_i\|_\infty$, proves $\min_\varepsilon \|V\varepsilon\|_1 \le \max(d - 1, d - 2 + 2\mu)$, attained with literal equality for every $d \ge 2, n \equiv d \pmod 2, \mu \in [1/2, 1]$.
3. **3-Line Homotopy-Free, Determinant-Free Algebraic Proof & Quantitative Lower Bound for `Lemma 4.1`:** Eliminates continuous homotopy, IVT, and Cramer's rule via $\langle s, Ab \rangle = \langle s, u \rangle$ ($s_j = -1, s_i = \sgn(b_i)$), proving over any ordered field the sharp bound $b_j \ge 2u_j - 1 > 0$ (exact tightness `ratio = 1`!).
4. **Exact Zero-Float Verification & Lean 4.36.0 Formalization:** `99/99` exact-$\mathbb{Q}$ deterministic balances + `48/48` sharpness + `500/500` cone-matrix checks + `8/8` zero-`Classical.choice` Lean 4 theorems.
