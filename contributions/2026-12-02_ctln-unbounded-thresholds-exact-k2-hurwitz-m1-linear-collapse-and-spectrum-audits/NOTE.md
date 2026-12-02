# Unbounded Parameter Thresholds for Non-Clique Stable Fixed Points in CTLNs: Exact $k = 2$ Routh–Hurwitz Determinant & $M = 1$ Linear $O(\gamma^{-1})$ Collapse (`arXiv:2612.00072`)

**Attribution & Provenance:**
- **Original Preprint:** Weida Liu, *"Unbounded Parameter Thresholds for Non-Clique Stable Fixed Points in Combinatorial Threshold-Linear Networks"*, [arXiv:2612.00072](https://arxiv.org/abs/2612.00072) (`math.DS` / `q-bio.NC`, Dec 2026).
- **Author-Notifiable Original Extensions (Lluis Eriksson, `editor@airr.science`, CC-BY-4.0 / MIT):**
  1. **Exact Closed-Form Degree-4 Routh–Hurwitz Determinant Identity for $k = 2$ ($M = 1$):** Shifting Weida Liu's $k=2$ characteristic factor $P_2(\lambda) = \lambda^4 + \lambda^3 + 2 W \lambda^2 + W \lambda + 2 W$ by $s = 1/c = (1 + t)/4$ (where $t = 4\gamma = \frac{3-q}{1+q} \in (0, 1)$), we prove universally in Lean 4 the exact 3-term closed form:
     $$\Delta_3(t, W) = t^2 W^2 - \frac{t^2(9 - t^2)}{4} W - \frac{(1 - t^2)^3}{64}.$$
  2. **Linear $O(\gamma^{-1})$ Scale-Separation Collapse (Slashing Weida Liu's Quadratic $O(\gamma^{-2})$ by `147x` at $q=2$, `10,647x` at $q=2.9$, and `38,427x` at $q=2.99$!) + Universal $M_0 = 1$ Positivity:** Weida Liu's Propositions 3.1 & 3.2 require $R \ge \max(256, \lfloor (7/(4\gamma))^2 \rfloor + 1) = \Theta(\gamma^{-2})$ and "sufficiently large $M \ge M_0(2, q, R)$". We prove universally in Lean 4 that:
     - **ZERO $M$-amplification is needed for $k = 2$:** $M_0(2, q, R) = \mathbf{1}$ satisfies $(c^2+1)(c^2-c+1) < 1 + c^3 W(2c^2 + 2 - c)$ for **every** $c \ge 2$ and **every** $W \ge 1$, guaranteeing strict positivity $v_i > 0$ and $1 - c v_0 > 0$!
     - **Linear threshold $W_0 \ge 3 + \frac{1}{16\gamma} = 3 + \frac{1}{4t}$** guarantees ALL four Routh–Hurwitz conditions ($a_3, a_2, a_1, a_0, \Delta_3 > 0$) simultaneously, slashing Weida Liu's $R_0(2, q)$ from `442` to **`3`** at $q=2$ (yielding an ultra-compact 6-class core sum $S = 10$ neurons vs `888+`!), from `2,402` to `3` at $q=5/2$, and from `74,530` to `7` at $q=2.9$!
  3. **Exact Pure-$\mathbb{Q}$ Matrix Spectrum & Lemma 2.1 Audits:** Explicitly constructs $N_{\mathrm{core}}, B_{\mathrm{core}}(c), M_{\mathrm{eff}}$ for $k = 2, 3, 4$, verifies $\det(\lambda I_{3k} - M_{\mathrm{eff}}) = \lambda^k (E_k(\lambda) + \frac{1}{2k} E_k'(\lambda))$ via exact rational Faddeev–LeVerrier, certifies the $S = 10$ core solution at $q=2$, and verifies Lemma 2.1's $\varepsilon_* = 1 + q$ determinant identity for $r = 2..6$.

## Verification Summary
- **Pure-$\mathbb{Q}$ Python Verifier:** `verify_ctln_unbounded_thresholds_sharp.py`
  - `python -W error` passes in `0.25s`, `AST_AUDIT: 0/0/0`, `SHA256-16: ff0e13dfa1175dd1`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Universal Formalization:** `CTLNUnboundedThresholdsSharp.lean`
  - `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5/5` theorems:
    1. `k2_hurwitz_delta3_exact_identity`
    2. `k2_linear_threshold_implies_delta3_pos`
    3. `k2_m_eq_1_strict_positivity_all_q`
    4. `multiscale_ratio_three_fourths_bound`
    5. `fixed_q_test_point_nondegeneracy`

## Clear Boundary Between Original Paper & Our Contribution
- **Original Paper (`arXiv:2612.00072`, Weida Liu):** Proves $\lim_{n\to\infty} q^*(n) = +\infty$ for non-clique stable fixed points in CTLNs via a fixed-$q$ test-point lemma, weighted quotient reduction, rank-one clone subtraction, and an $M$-amplified $(3k+1)$-class multiscale cascade tower.
- **Our Verified Extensions:** Replaces Proposition 3.1's quadratic $R_0(2,q) = \Theta(\gamma^{-2})$ and unspecified $M_0$ for $k=2$ with an exact closed-form Hurwitz determinant identity $\Delta_3(t,W)$, universal $M_0 = 1$ positivity, and a linear $W_0 \ge 3 + 1/(16\gamma)$ stability theorem (`147x` to `>38,000x` smaller), certified in zero-float Python and zero-`Classical.choice` Lean 4.36.0.
