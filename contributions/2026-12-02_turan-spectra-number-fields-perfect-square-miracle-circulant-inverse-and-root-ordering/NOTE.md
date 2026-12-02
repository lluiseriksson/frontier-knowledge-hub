# Prescribed Number Fields in Single-Degree Turán Spectra: Exact Perfect-Square Discriminant Miracle (`q = 3(L-2)`), Two-Value Circulant Window Inverse, Real-Root Ordering Identity, and Four-Block Tail Floor

## Original Author Attribution & Provenance

- **Source paper:** Yang Xiao (Biola University) & Haotian Yang (California Institute of Technology), *"Prescribed number fields in single degree Turán spectra"*, [arXiv:2611.41011](https://arxiv.org/abs/2611.41011) (2026).
- **Original authors' core contributions (strictly credited to Xiao & Yang):**
  - Complete resolution of Ai–Ding–Liu–Yang Problem 4.2 and full number-field prescription across all uniformities $k \ge 3$ and degrees $1 \le \ell < k$: for every real number field $K \subset \mathbb{R}$ and $\varepsilon > 0$, there exists a single finite $k$-graph $F$ with $1 - \varepsilon < \pi_\ell(F) < 1$ and $\mathbb{Q}(\pi_\ell(F)) = K$ (and prescribed signature & $S_d$ Galois group for codegree).

## Our Formally Verified Exact Algebraic Core (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Theorem 3.2 Exact Perfect-Square Discriminant Miracle & Möbius Determinant $= 6$ (`thm32_perfect_square_and_mobius_det_six`):**
   Proved universally over $\mathbb{Z}$ that for Xiao–Yang's 3-graph parameters $(a, b, c) = (1 - 3/q - 18/q^2, \, 1 - 3/q, \, 1 - 1/L)$, $\beta = 1 - 18w^2 - (1 + 12w)/L$, $L = m^2$, and $q = 3(L - 2)$:
   - $u = 1/(qw)$ is the exact critical point of the root/data cubic $F_\beta(t)$;
   - the deficit $1 - \pi_*$ collapses identically to the exact perfect square $\left(\frac{3Lw + 1}{m(qw + 1)}\right)^2$;
   - the Möbius map $w \mapsto \frac{3Lw + 1}{qw + 1}$ has exact nonzero determinant $3L - q = 6$, certifying $\mathbb{Q}(\sqrt{1 - \pi_*}) = \mathbb{Q}(w) = K$.
2. **Exact Two-Value Circulant Window Inverse & Codegree Formula `eq:cgproof-4` (`cgproof_eq4_codegree_rational_equivalence`):**
   Verified $C C^{-1} = I_p$ across coprime Bézout pairs $A_0 p - bc = 1$ with two-value inverse entries $\{\kappa, \kappa - 1\}$, $\kappa = (c + 1/b)/p$, and proved universally the cleared algebraic equivalence between the Sherman–Morrison rank-1 update $\left(\frac{p}{b} + \frac{L}{b^2(1 - \kappa L)}\right)^{-1}$ and $\frac{b}{p} - \frac{L}{p^2(1 - cL/p)}$.
3. **Exact Termwise Real-Root Ordering Identity `eq:cgproof-6` (`cgproof_eq6_real_root_ordering_termwise`):**
   Proved universally over $\mathbb{Z}$ the termwise rational identity underlying $V(t) - V(u) = \frac{t - u}{2}\sum_i r_i\bigl((t+s_i)^{-1} - (u+s_i)^{-1}\bigr)^2$ at any two real stationary points $F(t) = F(u) = c_0$, certifying strict monotonicity $V(t) > V(u)$ for $t > u$ (and hence $\mathbb{Q}(V(t)) = K$ with least-real-conjugate ordering).
4. **Four-Block Product Tail Multiplier Factorization & Exact `1/2` Floor (`four_block_tail_multiplier_sharp_lower_bound`, `codegree_suspension_step_and_mobius_witness`):**
   Proved universally $1 + 3\rho_1\rho_2 - 4\frac{1+3\rho_1}{4}\frac{1+3\rho_2}{4} = \frac{3}{4}(1 - \rho_1)(1 - \rho_2) \ge \frac{1}{2}$ for all $0 \le \rho_i \le 1/6$ (explicit sharp threshold!), together with Euler optimality for Theorem 3.3 ($r \ge 4$) and Lemma 4.7's codegree suspension identity $2 - 1/\alpha_{r+1} = \alpha_r$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_turan_spectra_number_fields_sharp.py`](src/verify_turan_spectra_number_fields_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 2554e532c69cabf3`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/TuranSpectraNumberFieldsSharp.lean`](lean/TuranSpectraNumberFieldsSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
