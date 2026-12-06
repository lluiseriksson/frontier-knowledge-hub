# Cycle #1030 - Cihan Bahran (arXiv:2509.23998): Page-Independent Local Degree Bounds for FI-Module Spectral Sequences

- **Source:** arXiv:2509.23998 (*Local degrees of $\mathbf{FI}$-modules through spectral sequences*, Cihan Bahran).
- **Topic:** Establishes sharp, page-independent bounds on the local cohomology degrees $h^j(V_r^k)$, local degree $h^{\max}(V_r^k)$, and Castelnuovo-Mumford regularity across all pages $r \ge r_0$ of a cohomological single-graded spectral sequence of $\mathbf{FI}$-modules $(V_r^\star)$, improving on page-growing bounds of Church-Miller-Nagpal-Reinhold via $C_k = \max\{h^0(V_{r_0}^{k+1}), h^1(V_{r_0}^k), 2\delta(V_{r_0}^k) - 2, 2\delta(V_{r_0}^{k-1}) - 2\}$.
- **Key Verified Facts:**
  - Exact combinatorial verification of $\mathbf{FI}$-module polynomial stabilization on projective generators $M(d)$ ($\dim_\mathbb{Q} M(d)_n = \binom{n}{d} \cdot d!$ vs free $M(m)_n = \binom{n}{m}$ binomial polynomials of stable degree $\delta = d$) and difference operator $\Delta = \operatorname{coker}(\mathrm{id} \to \Sigma)$.
  - Exact multi-page spectral sequence cochain simulation over $\mathbb{Q}$ (`Fraction`) across free + torsion $\mathbf{FI}$-module complexes, verifying $h^0(V_r^k) \le C_{k-1}$, $h^1(V_r^k) \le C_k$, and $h^j(V_r^k) \le \max(-1, 2\delta_k - 2j + 2)$ identically for $r = r_0, \dots, r_0 + 4$.
  - 20 Lean 4 theorems verify Bahran's $C_k$ upper-bound inequalities, $2\delta - 2j + 2$ shifts, and stable-degree polynomial monotonicity in pure constructive `Nat`.
