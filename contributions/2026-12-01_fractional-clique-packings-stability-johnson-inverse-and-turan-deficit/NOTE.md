# Sharp Fractional Clique Packings: Complete Equality Classification, Universal Johnson-Scheme Saturation & Local $L^2$ Stability, Finite-Turán Deficit Law, and Multi-Scale Chord Barriers (`arXiv:2611.41062v1`)

- **Contribution:** `#65` (Sweep `#56`, `OPP-2026-12-01-73`)
- **Date:** `2026-12-01`
- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Target Paper:** Jialin He & Fuhong Ma, *Sharp fractional clique packings in clique-free graphs*, `arXiv:2611.41062v1` (2026-11-30).
- **License:** CC-BY-4.0 (note/analysis), MIT (Python verifier & Lean 4 kernel).

---

## 1. Context & What Is Already Settled in He–Ma (`arXiv:2611.41062v1`)

For integers $r \ge 3$ and $M \ge r$, let $\rho_j = \frac{j-1}{2j}$ and
$$\gamma_{r,M} := \min\!\left\{1, \frac{2(M-1)}{r(M-r+1)}\right\}.$$
He and Ma (`Theorem 1.1`) prove that every $n$-vertex $K_{M+1}$-free graph $G$ satisfies the finite asymptotic-Turán bound
$$\nu_r^*(G) \ge \gamma_{r,M}\bigl(e(G) - \rho_{r-1} n^2\bigr),$$
with sharp uniform coefficient $\gamma_{r,M}$ for every pair $(r, M)$, and derive the optimal integer-packing coefficient $\beta_{r,H} = \min\{1, \frac{2(\chi(H)-2)}{r(\chi(H)-r)}\}$ (`Corollaries 1.2–1.3`). In Section 4 (*Concluding remarks*, L700–734), He and Ma explicitly highlight three open structural questions:
1. **Equality classification & stability (L726–728):** *"The equality constructions prove sharpness but do not classify all equality cases. A stability theorem would require a description of both near-extremal fractional covers and part sizes."*
2. **Finite-Turán normalization vs. $\rho_{r-1} n^2$ (L718–724):** Observing on $K_5$ that $\nu_4^*(K_5) = \frac{5}{3} < 2 = e(K_5) - t_3(5)$ and $\nu_3^*(K_5) = \frac{10}{3} < \frac{32}{9} = \frac{8}{9}(e(K_5) - t_2(5))$, noting that finite corrections require additional information.
3. **Density curve beyond linear coefficients (L703–716):** Determining the optimal fractional packing density curve for $M \ge r + 2$.

This contribution resolves or sharpens all three fronts with exact, machine-verified formulas in pure zero-float Python (`SHA256-16: 016b3820a2074acf`) and zero-dependency Lean 4.36.0 (`FractionalCliquePackings.lean`, 9/9 headline theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `4.80s`).

---

## 2. Main New Results

### Theorem 1 — Complete Equality Classification & Exact $L^2$ Stability for $M = r$, Plus 2D Extremal Simplex Continuum for $M = r + 1$

1. **Exact $L^2$ identity for $M = r$:** On any complete $r$-partite blow-up $K_{a_1,\dots,a_r}$ with $a_1 \ge \dots \ge a_r \ge 0$ and $\sum_{i=1}^r a_i = 1$, using $\nu_r^*(K_a) = a_{r-1} a_r$ (He–Ma Lemma 3.2) and $e(K_a) = \frac{1}{2}(1 - \sum_{i=1}^r a_i^2)$, we have the **exact global identity**:
   $$\nu_r^*(K_a) - \bigl(e(K_a) - \rho_{r-1}\bigr) = \frac{1}{2}\!\left[\sum_{i=1}^{r-2}\left(a_i - \frac{1}{r-1}\right)^2 + \left(a_{r-1} + a_r - \frac{1}{r-1}\right)^2\right].$$
   Consequently, equality holds **if and only if** $a_1 = \dots = a_{r-2} = \frac{1}{r-1}$ and $a_{r-1} + a_r = \frac{1}{r-1}$ — a complete 1-parameter continuum $a_{r-1} = \frac{1}{r-1} - t, a_r = t$ ($0 \le t \le \frac{1}{2(r-1)}$) generalizing He–Ma's single unbalanced point $(2t,\dots,2t,t,t)$.
2. **2D extremal simplex continuum for $M = r + 1$:** For $M = r + 1$ ($\gamma_{r,r+1} = 1$), in addition to the balanced Turán point $T_{r+1}$ ($a_i = \frac{1}{r+1}$), the entire **2-dimensional simplex**
   $$a_1 = \dots = a_{r-2} = \frac{1}{r-1}, \qquad a_{r-1} + a_r + a_{r+1} = \frac{1}{r-1}, \qquad a_{r-1}, a_r, a_{r+1} \ge 0$$
   attains exact equality $\nu_r^*(K_a) = e(K_a) - \rho_{r-1}$. This is certified simultaneously by:
   - **Primal packing** (3 cliques): $x_{\{1,\dots,r-2,u,v\}} = a_u a_v$ for $\{u,v\} \subset \{r-1,r,r+1\}$ (all edge loads valid via $a_u(a_v+a_w) \le \frac{a_u}{r-1}$ and $3(a_{r-1}a_r + a_{r-1}a_{r+1} + a_r a_{r+1}) \le (a_{r-1}+a_r+a_{r+1})^2 = \frac{1}{(r-1)^2}$);
   - **Dual $K_r$-cover**: $w_{uv} = 1$ on the triangle $\{r-1,r,r+1\}$ and $0$ elsewhere (every $r$-subset of $[r+1]$ contains $\ge 2$ tail vertices, hence $\ge 1$ covered edge, with total cost $a_{r-1}a_r + a_{r-1}a_{r+1} + a_r a_{r+1} = e(K_a) - \rho_{r-1}$).

Formalized universally for all $r \ge 3$ in `m_eq_r_exact_l2_stability_identity` and `m_eq_r_plus_1_2d_continuum_packing_valid`.

---

### Theorem 2 — Universal Closed-Form Johnson-Scheme $K_r$-Decomposition, Explicit Saturation Ball, Exact Local Quadratic Stability, & Bimodal Global Barrier ($M \ge r + 2$)

1. **Universal Johnson-scheme inversion formula:** For EVERY $r \ge 3$ and $M \ge r + 2$, and ANY symmetric edge weights $w_{ij}$ ($1 \le i < j \le M$) with $W(I) = \sum_{\{i,j\}\subset I} w_{ij}$, $D(I) = \sum_{i\in I} d_i$ ($d_i = \sum_{j \ne i} w_{ij}$), and $W_{\mathrm{tot}} = \sum_{i<j} w_{ij}$, the closed-form clique assignment
   $$x_I := \frac{1}{\binom{M-4}{r-2}}\!\left(W(I) - \frac{r-2}{M-3}\,D(I) + \frac{(r-2)(r-1)}{(M-2)(M-3)}\,W_{\mathrm{tot}}\right)$$
   satisfies $\sum_{I \supseteq \{i, j\}} x_I = w_{ij}$ identically on every edge $\{i, j\}$ (explaining the sharp $M = r + 2$ phase transition via $\binom{M-4}{r-2} > 0 \iff M \ge r + 2$). Proved universally via exact incidence cancellations for overlap classes $t = 2, 1, 0$ (`johnson_scheme_binomial_inverse_identities`) and certified with literally 0-axiom/`[propext]` concrete checks for $(3,5), (3,6), (4,6)$ (`johnson_concrete_saturation_certs`).
2. **Exact perturbation expansion & universal nonnegative saturation ball:** Setting $a_i = \frac{1}{M} + \delta_i$ ($\sum \delta_i = 0$), $s_I = \sum_{i\in I}\delta_i$, $Q_I = \sum_{i\in I}\delta_i^2$, $Q_{\mathrm{all}} = \sum_{i=1}^M \delta_i^2$:
   $$\binom{M-4}{r-2} x_I = \frac{(M-r)(M-r-1)}{(M-2)(M-3) M^2} + \frac{M-r-1}{M(M-3)} s_I + \frac{1}{2} s_I^2 + \frac{2r-M-1}{2(M-3)} Q_I - \frac{(r-2)(r-1)}{2(M-2)(M-3)} Q_{\mathrm{all}}.$$
   Whenever $\|\delta\|_\infty \le \frac{M-r}{2 r M (M-2)}$, **every single clique weight $x_I > 0$ strictly** for ALL $r \ge 3$ and ALL $M \ge r + 2$ (`johnson_scheme_saturation_radius_universal`, proved universally by elementary two-case quadratic bounding and the exact margin $4r(M-2)(M-r-1) > M(M-r)$).
3. **Exact local quadratic stability on the saturation ball:** On the entire explicit ball $\|\delta\|_\infty \le \frac{M-r}{2 r M (M-2)}$, every edge is saturated ($\nu_r^*(K_a) = \frac{e(K_a)}{\binom{r}{2}}$), yielding the **exact local quadratic stability identity** (`local_quadratic_stability_identity_all_r_M`, independently cross-checked against exact-`Fraction` Bland-rule simplex LPs):
   $$\nu_r^*(K_a) - \gamma_{r,M}\bigl(e(K_a) - \rho_{r-1}\bigr) = \frac{(r-2) M}{r(r-1)(M-r+1)} \sum_{i=1}^M \delta_i^2.$$
4. **Bimodal global stability barrier near $T_{r-1}$:** Taking $a = (\frac{1-\varepsilon}{r-1},\dots,\frac{1-\varepsilon}{r-1},\varepsilon,0,\dots,0)$ (support $N = r$), we have $\mathrm{exc} = \frac{\varepsilon}{r-1} - \frac{r}{2(r-1)}\varepsilon^2 \to 0$ and $\nu_r^* - \gamma_{r,M}\,\mathrm{exc} = (1 - \gamma_{r,M})\frac{\varepsilon}{r-1} + O(\varepsilon^2) \to 0$, while $\|a - \frac{1}{M}\mathbf{1}\|_2^2 \to \frac{M-r+1}{M(r-1)} > 0$. Thus any global stability theorem for $M \ge r + 2$ **must** measure distance to the bimodal locus $\{T_{r-1}, T_M\}$ or normalize by the excess $\mathrm{exc}$ (i.e. control $\nu_r^* / \mathrm{exc} - \gamma_{r,M}$ rather than raw additive gap).

---

### Theorem 3 — Exact Universal Finite-Turán Correction Law & Zero-Gap Sharpness (Resolving He–Ma §4 L718–724)

For all integers $r \ge 3$ and $n \ge 1$ with $q = n \bmod (r - 1)$, we have the exact identity (`finite_turan_deficit_exact_law`):
$$\rho_{r-1} n^2 - t_{r-1}(n) = \frac{q(r - 1 - q)}{2(r - 1)}.$$
Substituting into He–Ma Theorem 1.1 yields the **exact universal finite-Turán lower bound** for every $K_{M+1}$-free graph $G$ on $n$ vertices:
$$\nu_r^*(G) \ge \gamma_{r,M}\bigl(e(G) - t_{r-1}(n)\bigr) - \gamma_{r,M}\frac{q(r - 1 - q)}{2(r - 1)},$$
with:
- **Zero deficit** whenever $(r - 1) \mid n$ (and for all $n$ when $M = r$, by He–Ma Proposition 3.3);
- **Exact zero-gap attainment** by $T_M(n)$ for EVERY $n = m M$ ($M \ge r + 1$) with $n \equiv q \pmod{r - 1}$ — simultaneously explaining and unifying both of He–Ma's $K_5$ counterexamples ($n = M = 5$):
  - $r = 4, q = 2, \gamma_{4,5} = 1 \implies \text{deficit} = 1 \cdot \frac{2 \cdot 1}{6} = \frac{1}{3}$ (matching $2 - \frac{5}{3} = \frac{1}{3}$);
  - $r = 3, q = 1, \gamma_{3,5} = \frac{8}{9} \implies \text{deficit} = \frac{8}{9} \cdot \frac{1 \cdot 1}{4} = \frac{2}{9}$ (matching $\frac{32}{9} - \frac{10}{3} = \frac{2}{9}$).
  Both are certified with literally 0 axioms in `finite_turan_k5_certificates`.

---

### Theorem 4 — Exact Gram Support Rigidity ($N = M$), Unweighted Unit-Vector Average Identity, & Multi-Scale $K_s$-Chord Dominance Barrier

1. **Full support rigidity at equality ($M \ge r + 2$):** In He–Ma's Gram reduction (`Section 3`, L593–605) with $C = \frac{2(M-1)}{r(M-r+1)}$ and $L_N = \frac{r(N-r)}{N-1}$, we prove universally (`gram_support_rigidity_and_multiscale_chord_dominance`):
   $$1 - \frac{C\bigl(r + (r-2) L_N\bigr)}{2(r-1)} = \frac{(r-2)(M - N)}{(N - 1)(M - r + 1)} \qquad (r \le N \le M).$$
   This vanishes iff $N = M$ and is **strictly positive** for all $r \le N < M$. Combined with Proposition 3.3 and $C < 1$ for $M \ge r + 2$ (ruling out $N \le r$ with positive excess), **every positive-excess equality case for $M \ge r + 2$ must have full support $N = M$**.
2. **Unweighted unit-vector average identity:** For ANY unit vectors $v_1,\dots,v_M$ with $T = \sum_{i=1}^M v_i$,
   $$\frac{1}{\binom{M}{r}}\sum_{|I|=r}\left\|\sum_{i\in I} v_i\right\|^2 = L_M + \frac{r(r-1)}{M(M-1)}\|T\|^2.$$
   At uniform weights ($T = 0$), this bypasses Tinarrage's approximate Carathéodory theorem entirely and shows that equality $\min_{|I|=r} \|\sum_{i\in I} v_i\|^2 = L_M$ forces every $r$-subset to achieve squared norm $L_M$ identically.
3. **Multi-scale $K_s$-chord dominance barrier:** Lifting He–Ma Theorem 1.1 from $K_s$-packings ($r \le s \le M - 1$) gives linear lower bounds $\ell_s(d) := \frac{s(s-1)}{r(r-1)}\gamma_{s,M}(d - \rho_{s-1})$ on $\nu_r^*$ at edge density $d$. We prove universally that:
   - Every chord $\ell_s$ passes through the **identical right endpoint** $\ell_s(\rho_M) = \frac{\rho_M}{\binom{r}{2}}$;
   - The slopes $\mu_s = \frac{2(M-1)(s-1)}{r(r-1)(M-s+1)}$ are **strictly increasing** in $s$, with exact increment $\mu_{s+1} - \mu_s = \frac{2(M-1)M}{r(r-1)(M-s)(M-s+1)} > 0$.
   Hence $\ell_r(d) - \ell_s(d) = (\mu_s - \mu_r)(\rho_M - d) > 0$ for all $d < \rho_M$ and all $r < s \le M - 1$: multi-scale linear lifting NEVER beats $\ell_r(d)$ at any density $d \le \rho_M$.

---

## 3. Verification Artifacts & Honest Scope

- **Python verifier:** [`src/verify_fractional_clique_packings.py`](src/verify_fractional_clique_packings.py) — pure stdlib (`int`, `Fraction`, `math`, `ast`, `hashlib`), `python -W error`, `AST_AUDIT: float_literals=0 float_calls=0 ast_Div=0 PASS`, 6,915 exact checks (including exact-`Fraction` Bland-rule simplex LP cross-checks), `SHA256-16: 016b3820a2074acf`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 kernel:** [`lean/FractionalCliquePackings.lean`](lean/FractionalCliquePackings.lean) — zero dependencies, `lean -DwarningAsError=true` `EXIT=0` in `4.80s`, 9/9 headline theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`finite_turan_k5_certificates`: 0 axioms; `johnson_concrete_saturation_certs`: `[propext]`; 7 universal theorems: `[propext, Quot.sound]`).
- **Honest scope:** Theorem 2 proves exact local $L^2$ stability on the explicit $\ell_\infty$ ball $\|\delta\|_\infty \le \frac{M-r}{2 r M (M-2)}$ around $T_M$ and proves full support rigidity ($N = M$) at equality for $M \ge r + 2$, while Theorem 2(4) demonstrates why a global stability statement requires bimodal or excess-normalized formulation; classifying whether any non-balanced full-support ($N = M$) positive-excess equality cases exist outside the saturation ball for $M \ge r + 2$ remains open (and naturally ties to equality characterization in Tinarrage's approximate Carathéodory lemma).
