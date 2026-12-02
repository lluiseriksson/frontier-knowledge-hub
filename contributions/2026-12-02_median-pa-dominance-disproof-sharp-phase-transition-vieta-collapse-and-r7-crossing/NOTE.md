# Disproof and Sharp Phase-Transition Repair of Complete Hub Dominance, Exact Vieta Collapse, and Median-of-$(2k+1)$ Condensation in Preferential Attachment

**Target preprint:** Ben Andrews & Jonathan Jordan, *Co-existence or dominance of types in preferential attachment models with middle-of-three fitness choice*, [`arXiv:2611.41509`](https://arxiv.org/abs/2611.41509).  
**Author:** Lluis Eriksson (`editor@airr.science`)  
**Licenses:** MIT (`verify_median_pa_condensation_sharp.py`, `MedianPACondensationSharp.lean`), CC-BY-4.0 (`NOTE.md`).

---

## Executive Summary

We deliver four exact mathematical results on `arXiv:2611.41509`, combining a **genuine disproof and sharp phase-transition repair of the preprint's headline `Theorem 2.5` (`thm:dominance`), `Proposition 4.6` (`prop:ordered`), and `Remark 2.1`** with three exact structural strengthenings:

1. **Universal Type-Dynamics Equation, Disproof of `Theorem 2.5` / `Proposition 4.6` / `Remark 2.1`, and Sharp Dominance Phase Transition:**
   - Using Andrews & Jordan's own fitness–ancestry independence framework (`Lemma 4.3`, `(*)`), we prove the **exact universal drift factorization** for arbitrary $m \ge 1$, $\alpha > -m$, and type-assignment vector $\mathbf{u} = (u_0, \dots, u_m) \in [0, 1]^{m+1}$ around a type-1 persistent hub of weight $J$ and per-edge attachment probability $\rho = \bigl(2 + \frac{\alpha}{m}\bigr)J$:
     $$(1 - \rho)\, F_{\mathrm{type}}(W_1) = (m + \alpha)\Bigl(\rho + (1 - \rho)\, B_{\mathbf{u}}(p_1) - p_1\Bigr), \qquad p_1 = \rho + (1 - \rho)\frac{W_1 - J}{1 - J},$$
     where $B_{\mathbf{u}}(p) = \sum_{k=0}^m \binom{m}{k} p^k (1 - p)^{m-k} u_k$.
   - This immediately recovers `Theorem 2.4` ($m = 1$) in 3 lines and **refutes `Proposition 4.6` and `Theorem 2.5`** for every $m \ge 2$ whenever $(1 - \rho)\, m(1 - u_{m-1}) > 1$:
     - **Fatal flaw diagnosed (`Proof of Proposition 4.6`, line 528):** For $\mathbf{u} = (0, \dots, 0, 1)$ ("green vertices"), joining generation $\le k$ requires **all $m$** parents (not at least one as in `Lemma 4.3`), producing the nonlinear iteration $p^{(k+1)} = \rho + (1 - \rho)(p^{(k)})^m$ rather than a geometric series.
     - **Sharp dichotomy for $\mathbf{u} = (0, \dots, 0, 1)$ ($m \ge 2$):** $W_1 \to 1$ globally on $[J, 1]$ **if and only if** $\rho \ge 1 - \frac{1}{m}$. For every $0 < \rho < 1 - \frac{1}{m}$, $W_1 = 1$ is strictly repelling ($H'(1) = m(1 - \rho) - 1 > 0$) and there is a unique globally attracting (on $[J, 1)$) interior coexistence equilibrium $W_1^* < 1$. **Explicit rational counterexample ($m = 2$):** $\alpha = -\frac{17}{16} < -1$, hub fitness $x = \frac{1}{2} \implies J = \frac{1}{4}$, $\rho = \frac{47}{128} < \frac{1}{2}$, exact interior attractor $p^* = \frac{\rho}{1 - \rho} = \frac{47}{81}$ and $W_1^* = J + (1 - J)(p^*)^2 = \frac{1099}{2187} \approx 0.502515 < 1$.
     - **Disproof of `Remark 2.1` (`pick random visible type`, $m = 3$, $\mathbf{u} = (0, 1/2, 1/2, 1)$):** $H_{\mathrm{vis}}(p) = (1 - p)\bigl(\rho - (1 - \rho) p(p - \frac{1}{2})\bigr)$, so $W_1 \to 1$ **if and only if** $\rho \ge \frac{1}{3}$. At $\alpha = -\frac{195}{128} < -\frac{3}{2}$, $x = \frac{1}{2}$, we have $J = \frac{1}{8}$, $\rho = \frac{191}{1024} < \frac{1}{3}$, and a unique globally attracting interior coexistence limit $p^* = \frac{1 + \sqrt{1 + 16\rho/(1-\rho)}}{4} \in (0.7901, 0.7902)$, $W_1^* \in (0.7742, 0.7744) < 1$ (confirmed by exact discrete graph simulation from both $W_1^0 = J$ and $W_1^0 = 0.95$).
     - **Universal Repair of `Theorem 2.5`:** Because $B_{\mathbf{u}}(p) \ge p^m$ for every $\mathbf{u} \in [0, 1]^{m+1}$ with $u_m = 1$, the condition **$\rho \ge 1 - \frac{1}{m}$** guarantees $W_1 \to 1$ globally for arbitrary $\mathbf{u}$ with $u_m = 1$; and any rule with $B_{\mathbf{u}}(p) \ge p$ on $[0, 1]$ (such as the linear model $u_k = k/m$) achieves $W_1 \to 1$ for all $\rho > 0$.

2. **Exact Vieta Collapse of `Theorem 2.4` and Universal Two-Sided Hub-Size Envelope:**
   - For the middle-of-three cubic $F_1(y) = -2y^3 + 3y^2 - (2 + a)y + x(1 + a)$ ($a = \alpha/m \in (-1, -1/2)$) with ordered roots $f_1 < f_2 < f_3$, Vieta's relations force the exact algebraic identity
     $$\rho(a, x) = 3 J^2 - 2 J^3 + 3 f_P J (1 - J)^2 \equiv (2 + a)\, J(x, a),$$
     collapsing `Theorem 2.4` ($m = 1$) to $W_2 = \frac{J(2 + \alpha - (1 + \alpha)\epsilon_1)}{1 - (1 - (2 + \alpha)J)(1 - \epsilon_1)}$.
   - Shifting to the depressed cubic $z_i = f_i - \frac{1}{2}$ yields $J^2 + 3 z_2^2 = -(1 + 2a)$ and $-(1 + 2a)/4 - 3 z_2^2 = (z_2 - z_1)(z_3 - z_2) \ge 0$ (scaled by $2$), proving the **universal exact two-sided hub-size envelope** for every $x \in [\frac{1}{2} - s(a), \frac{1}{2} + s(a)]$:
     $$\frac{\sqrt{3}}{2}\sqrt{-(1 + 2a)} \le J(x, a) \le \sqrt{-(1 + 2a)}.$$

3. **Exact Weaker-Type Majority Boundary and 100%-Mutation Thresholds:**
   - From the collapsed `Theorem 2.4` formula, $2 W_2 - 1$ has exact numerator $(2 + \alpha) J - \epsilon_1(1 + \alpha J)$, giving the exact phase boundary $W_2 > \frac{1}{2} \iff \epsilon_1 < \frac{(2 + \alpha) J}{1 + \alpha J}$.
   - Even under **100% mutation** ($\epsilon_1 = 1$), $W_2 = J$ exactly, so the weaker type retains strict majority ($W_2 > \frac{1}{2}$) at the center $x = \frac{1}{2}$ iff $\alpha < -\frac{5}{8}$, and for **every** admissible hub fitness $x \in [\frac{1}{2} - s(\alpha), \frac{1}{2} + s(\alpha)]$ iff $\alpha < -\frac{2}{3}$.

4. **General Median-of-$(2k+1)$ Condensation: Exact Barabási–Albert Crossing at $r = 7$ and Universal $\alpha_{\mathrm{full}}(k) < 0$ Dichotomy:**
   - For median-of-$(2k+1)$ choice ($\Xi = \mathbf{e}_{k+1}^{(2k+1)}$), $g'_{2k+1}(y) = (2k+1)\binom{2k}{k} y^k (1 - y)^k$ achieves its unique global maximum $M_k = \frac{2k+1}{4^k}\binom{2k}{k}$ at $y = \frac{1}{2}$, with exact strict growth $M_{k+1}/M_k = \frac{2k+3}{2k+2} > 1$.
   - The condensation threshold $\frac{\alpha}{m} < \alpha_c(k) := M_k - 2$ evaluates to $\alpha_c(1) = -\frac{1}{2}$ ($r = 3$), $\alpha_c(2) = -\frac{1}{8}$ ($r = 5$), and **$\alpha_c(3) = +\frac{3}{16} > 0$ ($r = 7$)** — proving **$r = 7$ is the minimal odd median-choice size at which standard Barabási–Albert preferential attachment ($\alpha = 0$) condenses**.
   - Conversely, for every $k \ge 1$ and every $y \in (0, 1]$, $g_{2k+1}(y) \le y < 2y$ on $(0, \frac{1}{2}]$ and $g_{2k+1}(y) \le 1 < 2y$ on $(\frac{1}{2}, 1]$, proving **$\alpha_{\mathrm{full}}(k) = \max_{y \in (0, 1]} \frac{g_{2k+1}(y)}{y} - 2 < 0$ for every finite $k \ge 1$** (with exact $\alpha_{\mathrm{full}}(1) = -\frac{7}{8}$ via $9q^2 - 8(3pq - 2p^2) = (4p - 3q)^2$, and $\alpha_{\mathrm{full}}(2) \in (-0.8023, -0.8022)$ attained at $y^* = \frac{45 - \sqrt{105}}{48}$). Thus standard Barabási–Albert ($\alpha = 0$) never exhibits full-interval $(0, 1)$ persistent-hub condensation for any finite odd $r$.

5. **Minor Editorial Corrigenda Noted in `arXiv:2611.41509`:**
   - `Corollary 2.3(2)` (line 193): "degree $o(n)$" should read "degree $\Theta(n)$" (or "$O(n)$", matching the next sentence).
   - `Theorem 2.4` (line 209): duplicate clause `and $\mathbf{u} = (\epsilon_1, 1)$`.
   - `Lemma 4.1` (line 249): malformed expectation/bound `$\mathbb{E}(\xi_{n+1})|\mathcal{F}_n)=0$ and $\mathbb{E}(\xi_{n+1} \leq \frac{2m}{e_0+m(n+1)}$`.
   - `Theorem 2.5` vs `Section 1`: switches between 1-indexed ($\mathbf{u}_{k+1}$) and 0-indexed ($\mathbf{u}_0, \mathbf{u}_m$) notation.

---

## Verification Summary

- **Zero-float pure-$\mathbb{Q}$ verifier:** [`verify_median_pa_condensation_sharp.py`](verify_median_pa_condensation_sharp.py) — `AST_AUDIT: float_lits=0 float_calls=0 banned_imports=0`, runtime `0.41s`, `SHA256-16: 924bff4619d71ff3`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`MedianPACondensationSharp.lean`](MedianPACondensationSharp.lean) — compiles under `lean -DwarningAsError=true` in `4.79s` with `0 sorry`, `0 warnings`, and **`0 Classical.choice`** across all 7 headline theorems (`median_ba_crossing_r7`, `full_interval_condensation_impossible_ba`, `vieta_collapse_rho_eq_two_plus_alpha_J`, `hub_size_exact_envelope`, `weaker_type_majority_and_100pct_mutation`, `universal_type_drift_factorization`, `thm25_disproof_and_sharp_phase_transition`).
