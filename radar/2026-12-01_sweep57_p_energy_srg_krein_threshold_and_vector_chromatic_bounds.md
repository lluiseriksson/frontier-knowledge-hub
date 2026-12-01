# Sweep #57 Radar — $p$-Energy Lower Bounds for Vector Chromatic Numbers: Universal SRG Krein $3/2$ Theorem, Sharp $p_c = 2$ Lemma 2.1 Barrier, & Quantitative Interpolation (`arXiv:2611.41700v1`)

- **Date:** `2026-12-01`
- **Target:** Clive Elphick, Abhay Jayarajan, & M. Rajesh Kannan, *$p$-energy lower bounds for vector chromatic numbers*, [`arXiv:2611.41700v1`](https://arxiv.org/abs/2611.41700) (2026-12-01).
- **Contribution Package:** [`contributions/2026-12-01_p-energy-srg-krein-threshold-and-vector-chromatic-bounds/`](../contributions/2026-12-01_p-energy-srg-krein-threshold-and-vector-chromatic-bounds/NOTE.md) (`Contribution #66`, `OPP-2026-12-01-74`).
- **Cross-Repo Bridge:** `lluiseriksson/spectral-graph-extremal-geometry`.

## 1. Signal & Audit Summary

Elphick, Jayarajan, and Kannan study Conjecture 6.3 of Elphick–Tang–Zhang ($\chi_v(G) \ge 1 + \max\{\mathcal{E}_p^+/\mathcal{E}_p^-, \mathcal{E}_p^-/\mathcal{E}_p^+\}^{1/(p-1)}$ for $p \ge 2$):
- They prove the $\chi_{sv}(G)$ analogue for all real $p \ge 2$ via a symmetric doubly-stochastic eigenvector inequality (`Lemma 2.1` / `Theorem 2.2`).
- They prove the $\chi_v(G)$ bound for all integers $p \ge 2$ and all reals $p \ge n - 1$ (`Theorem 3.1`) via Guillot–Khare–Rajaratnam DNN powers.
- They exhibit generalized quadrangle SRGs $GQ(q, q^2)$ refuting the $\chi_{sv}(G)$ bound for all $1 < p < 3/2$ (`Theorem 4.2`), leaving $[3/2, 2)$ completely open.

## 2. Verified Frontier Deliverables (Contribution #66)

1. **Universal SRG Krein $3/2$ Theorem:** Proved unconditionally that **every** connected SRG satisfies the $\chi_v = \chi_{sv}$ bound for **every real $p \ge 3/2$** (making $GQ(q, q^2)$ asymptotically optimal across ALL SRGs!). The proof combines exact 3-line Hölder closure of Direction 1 ($p \in [1, 2]$), exact monotonicity of $(u^{2t}-1)/(1-a^t)$, the miracle factorization $f = \frac{k(m-1)(k+m)}{\mu(r+m)}$, and a full Lean 4 dense 2D polynomial reflection showing ALL **66 integer monomials** of the degree-$(16, 5)$ Krein-boundary polynomial $Q(a, d)$ ($r = 1+a \ge 1, m = r^2+d > r^2$) are strictly positive ($\min = +8$, $Q[a^0 d^3] = +384$, `0` negative terms), plus exact closure of $r = 0$, conference $v \ge 9$, and $C_5$ via $11^2 = 121 < 125 = 5^3$. Also proves indispensability of both Krein ($\lambda = 0$ fails by $\Theta(r)$) and the $-1$ in $m - 1$ ($Q_{\mathrm{big}}[0,0] = -1024$).
2. **Exact $p_c = 2$ Barrier for `Lemma 2.1`:** Explicit $(k+1) \times (k+1)$ rational symmetric doubly-stochastic bridge family $P_{k,y}$ satisfying $P_{k,y} x = -\alpha x$ identically and violating `Lemma 2.1` for every $p < 2 - \frac{1}{k} \to 2^-$ (with pure-integer zero-float power-sandwich certificates at $p = 8/5, 17/10, 7/4, 37/20, 19/10$, and literally 0-axiom Lean 4 certs for $k = 3, p = 8/5$ and $k = 5, p = 7/4$).
3. **Power-Mean Characterization, Single-Scale & Twin-Reduced Closure ($p \ge n_{\mathrm{twin}}(G) - 1$), & Minimum Counterexample Obstructions:** Closes Conjecture 6.3 for all real $p \ge 2$ on all single-scale graphs (one positive or one negative eigenvalue) and all graphs with $n_{\mathrm{twin}}(G) \le 5$, compresses `Theorem 3.1` from $p \ge n - 1$ to $p \ge n_{\mathrm{twin}}(G) - 1$, and establishes 4 necessary conditions on any non-integer $p > 2$ counterexample.
4. **Unconditional All-Real-$p \ge 2$ Quantitative Interpolation & Exact Kantorovich–Schweitzer Midpoint Law:** Closes every non-integer $p = m + \theta > 2$ unconditionally up to $n_\pm^{-\frac{\theta(1-\theta)}{p(p-1)}}$ ($\le n_\pm^{-\frac{1}{4p(p-1)}}$) and proves the size-independent Kantorovich–Schweitzer midpoint bound $\left(\frac{\sqrt{R_\pm}+1}{2 R_\pm^{1/4}}\right)^{-\frac{1}{p-1}}$ universally in Lean 4.

## 3. Verification Status

- `verify_p_energy_vector_chromatic.py`: `AST_AUDIT: 0/0/0 PASS`, 415 Krein-feasible SRGs + 66-monomial $Q(a,d)$ + 5 zero-float `Lemma 2.1` witnesses + twin-blowup & Kantorovich checks, `SHA256-16: a5020e44ee72b71f`, `OVERALL: ALL PASS`.
- `PEnergyVectorChromatic.lean`: `lean -DwarningAsError=true` `EXIT=0` (`4.12s`), 9/9 headline theorems, `0 sorry`, `0 warnings`, `0 Classical.choice` (1 literally 0-axiom cert).

## 4. Open Frontier Hook

Determine whether any **non-SRG** graph ($\ge 4$ distinct eigenvalues, necessarily satisfying $\chi_{sv}(G) < \xi_f(G)$) violates the $\chi_{sv}(G)$ $p$-energy bound in $[3/2, 2)$, or whether $p = 3/2$ is in fact the true graph-realizable threshold for $\chi_{sv}(G)$ despite `Lemma 2.1` failing all the way up to $p_c = 2$.
