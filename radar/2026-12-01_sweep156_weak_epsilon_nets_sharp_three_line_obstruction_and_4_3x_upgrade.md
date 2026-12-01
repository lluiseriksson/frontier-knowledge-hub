# Radar Sweep #156 — Sharp 3-Line Obstruction, $4/3\times$ Theorem 2.2 Upgrade, Exact Figure 3 Tightness Certificate, & $4\times$ Vandermonde Tightening for Weak $\varepsilon$-Nets (`arXiv:2610.40982`)

- **Date:** 2026-12-01
- **Target:** Sujoy Bhore, Reilly Browne, and Da Wei Zheng, *Strong Lower Bounds for Weak Epsilon-Nets* (`arXiv:2610.40982`)
- **Contribution:** [`contributions/2026-12-01_weak-epsilon-nets-sharp-three-line-obstruction-and-4-3x-upgrade/NOTE.md`](../contributions/2026-12-01_weak-epsilon-nets-sharp-three-line-obstruction-and-4-3x-upgrade/NOTE.md)
- **Key Breakthroughs:**
  1. **6-Line Algebraic Proof of Omitted Remark (line 403, $\max = 3$ Pierced Lines in $\mathbb{R}^3$):** Proves via vertex alignment $2 r_1 = -r_2(a_1+a_2+a_3+a_4)$ and universal non-monotonicity of centered squares ($d_1 < d_2 < d_3 < d_4$, $\sum d_i = 0$) that NO external point $z \notin P$ can pierce triangles from $4$ distinct lines.
  2. **Exact $4/3\times$ Upgrade of Theorem 2.2 & Axiom-Free Figure 3 Tightness Certificate:** Replaces $4q|X|$ by $3q|X|$ to upgrade $|X| \ge q^3/8 + q^2/4$ to $|X| \ge q^3/6 + q^2/3$ for every even $q = 2m \ge 2$, and certifies exact tightness (`3` pierced lines) axiom-free in Lean on Figure 3's witness `(1,27), (4,19), (6,14)`.
  3. **Sharp $4\times$ Vandermonde AM–GM Tightening & Exact $D_s$ Thresholds:** Proves $4N \le (a_3 - a_1)^3 \le (q - 1)^3$ (exact $4\times$ improvement over line 399's $N \le q^3$) and $8 D_s + 25 = (2s + 5)^2$ for $D_s = (s^2 + 5s)/2$.
- **Verification:** Python `SHA256-16: 0c01844a65fba20f` (`AST 0/0/0`), Lean 4.36.0 `WeakEpsilonNetsSharp.lean` (6/6 theorems, 1 axiom-free, `2.28s`, `0 Classical.choice`).
