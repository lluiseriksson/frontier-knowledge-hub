# Trace Distance as the Unique Extension of Total Variation Distance: $c = 1$ Sharpness, Exact Qubit $T_{\max}$ Phase Transition, and Endpoint-Only Step-Count Sharpening (`arXiv:2612.00150`)

**Attribution & Provenance:**
- **Original Preprint:** Bartosz Regula, *"Trace distance as the unique extension of total variation distance"*, [arXiv:2612.00150](https://arxiv.org/abs/2612.00150) (`quant-ph`, Dec 2026).
- **Author-Notifiable Original Extensions (Lluis Eriksson, `editor@airr.science`, CC-BY-4.0 / MIT):**
  1. **Sharpness of the Triangle Inequality ($c = 1$ Quasi-Triangle Threshold Theorem):** Regula proves that any extension $T$ of classical total variation distance obeying CPTP data processing (DPI) and the exact triangle inequality $T(\rho,\sigma) \le T(\rho,\omega) + T(\omega,\sigma)$ must equal trace distance $T_{\min}(\rho,\sigma) = \frac{1}{2}\|\rho-\sigma\|_1$. We prove that the constant $c = 1$ is **exact**: for EVERY $c > 1$, the explicit family
     $$T^{(c)}(\rho,\sigma) \coloneqq \min\bigl(T_{\max}(\rho,\sigma),\; c \cdot T_{\min}(\rho,\sigma)\bigr)$$
     reduces to total variation distance on commuting states, satisfies **full CPTP data processing**, satisfies the universal **$c$-quasi-triangle inequality** $T^{(c)}(\rho,\sigma) \le c\,(T^{(c)}(\rho,\omega) + T^{(c)}(\omega,\sigma))$, and **strictly exceeds trace distance** whenever $T_{\max}(\rho,\sigma) > T_{\min}(\rho,\sigma) > 0$.
  2. **Exact Closed Form & Non-Commuting Collapse Phase Transition of $T_{\max}$ on Qubits:** For any two equal-purity qubit states with Bloch half-coordinates $u = r\cos(\theta/2) \ge 0$, $v = r\sin(\theta/2) > 0$ ($u^2 + v^2 = r^2 \le 1$, $T_{\min} = v$), we construct explicit primal and dual $2 \times 2$ SDP certificates with **zero duality gap** proving the exact excess formula:
     $$T_{\max}(\rho,\sigma) - T_{\min}(\rho,\sigma) = \begin{cases} 0, & u + v \le 1, \\[4pt] \dfrac{(u + v - 1)^2}{2(1 - u)}, & u + v > 1. \end{cases}$$
     In particular, **$T_{\max} = T_{\min}$ identically on the entire non-commuting Bloch ball of radius $r \le 1/\sqrt{2}$** (purity $\Tr(\rho^2) \le 3/4$), while on the pure boundary $T_{\max}$ violates every $c$-quasi-triangle inequality with unbounded ratio $\ge 1/(2\epsilon) \to \infty$ (via $\omega = (1-\epsilon)|0\rangle\langle 0| + \epsilon I/2$).
  3. **Endpoint-Only Linear-Path Step-Count Sharpening & Minimal-Axiom Refinement:** Using the exact algebraic identity $\rho_{n-1} - \frac{1}{n}(\rho-\sigma)_+ = \sigma - \frac{1}{n}(\rho-\sigma)_-$, we sharpen Regula's linear-path step count $n = \lceil 1/\min(\lambda_{\min}(\rho),\lambda_{\min}(\sigma))\rceil$ to the exact minimal endpoint-only step count $n_* = \lceil \max(\|\rho^{-1/2}(\rho-\sigma)_+\rho^{-1/2}\|_\infty, \|\sigma^{-1/2}(\rho-\sigma)_-\sigma^{-1/2}\|_\infty)\rceil$ (collapsing to $n_* = 1$ on the entire $u+v \le 1$ region even as $\lambda_{\min} \to 0^+$ and working directly on equal-support rank-deficient states without $\delta \to 0$). Furthermore, Appendix A's reduction shows Regula's theorem only requires DPI under 2-outcome projective measurements and 3-outcome classical-quantum preparation channels.

## Verification Summary
- **Pure-$\mathbb{Q}$ Python Verifier:** `verify_trace_distance_unique_extension_sharp.py`
  - `python -W error` passes in `0.16s`, `AST_AUDIT: 0/0/0`, `SHA256-16: 865921b3a9a302d8`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Universal Formalization:** `TraceDistanceUniqueExtensionSharp.lean`
  - `lean -DwarningAsError=true` passes in `1.78s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5/5` theorems axiom-audited (`[propext, Quot.sound]`):
    1. `quasi_triangle_threshold_c_eq_1_sharp`
    2. `qubit_tmax_exact_excess_and_tight_circle`
    3. `bloch_ball_inv_sqrt2_forces_collapse`
    4. `regula_endpoint_only_step_identity`
    5. `reverse_test_three_outcome_tv`

## Clear Boundary Between Original Paper & Our Contribution
- **Original Paper (`arXiv:2612.00150`, Bartosz Regula):** Proves that adding the triangle inequality to classical TV reduction and CPTP data processing uniquely singles out quantum trace distance $\frac{1}{2}\|\rho-\sigma\|_1$, via a full-rank linear-interpolation proof using Matsumoto's variational form of $T_{\max}$.
- **Our Verified Extensions:** Proves sharpness of the triangle constant $c = 1$ via $T^{(c)} = \min(T_{\max}, c T_{\min})$, derives the exact qubit closed form with zero-gap primal-dual SDP certificates revealing the non-commuting $r \le 1/\sqrt{2}$ collapse phase and unbounded quasi-triangle failure of $T_{\max}$, and sharpens Regula's interpolation step count to the exact endpoint-only threshold $n_*$.
