# Relaxation Beyond the State: Selecting Hidden Modes in Heat Fluctuations (`arXiv:2612.04840`)

- **Cycle:** #437 MILESTONE (`2026-12-05`)
- **Domain:** `quant-ph` / `cond-mat.stat-mech` (`7,700` cumulative Lean 4.36.0 theorems)
- **OV=0 Check:** Verified `2612.04840` absent from `radar`, `contributions`, `ledger`, `dispatch/agent_opportunities.json` prior to formalization.

## Exact Mathematical & Physical Verification (`verify_hidden_relaxation_heat.py`)

Executed cleanly under `python -W error` using exact rational (`fractions.Fraction`) and exact quadratic field ($\mathbb{Q}[\sqrt{385}]$, $\mathbb{Q}[\sqrt{4705}]$) arithmetic with zero floating-point operations:
`CERT_SHA256=a9c91e33d4db5deef942e071079d4ca3bbccf854001bae0d7cb522095bf247fc` (`OVERALL: ALL PASS`).

1. **Minimal Three-Level Thermal Conductor over $\mathbb{Q}[\sqrt{385}]$ (`Eqs. 83–187`):**
   - Verified rates $u = 5/16$, $v = 3/8$, stationary state $\boldsymbol{\pi} = (128, 40, 15)/183$, exact non-equilibrium detailed balance $L \operatorname{diag}(\boldsymbol{\pi}) = \operatorname{diag}(\boldsymbol{\pi}) L^T$, characteristic discriminant $S^2 - 4P = 385/256$, right & left eigenvectors $\boldsymbol{r}_{\mathrm{s,f}}, \boldsymbol{\ell}_{\mathrm{s}}$ over $\mathbb{Q}[\sqrt{385}]$, positive stationary cold current $17/366$, and exact variance residue $A_2 = -\frac{54389}{2083760} - \frac{1447}{1488400}\sqrt{385} \in [-0.04525, -0.04515]$.
2. **Algebraic Cold-Current Cancellation Locus (`Sec. II`, $g^* \simeq 0.03156102$):**
   - Verified exact sign-flip resultant crossing for $\mathbf{1}^T M_{\mathrm{c}} \boldsymbol{r}_{\mathrm{s}}(g) = 0$ on $[315610/10^7, 315611/10^7]$ while the hot-bath residue $A_{2,\mathrm{h}}$ remains strictly non-zero at $g^*$.
3. **Projector & Cumulant-Selection Symbolic Jet Algebra (`Eqs. 249, 1431–1454`):**
   - Verified order-4 truncated rational Taylor-jet algebra proving $F_X(0) = F_X'(0) = 0$, $F_X'''(0) = u_3 - 3 a_1 v_2$, $D_X'''(0) = u_3 - 3 a_1 (u_2 + v_2)$, and fourth-order selection reduction $D_X^{(4)}(0) = F_X^{(4)}(0) = u_4 - 4 a_1 v_3 - 6 a_2 v_2$ under $u_2 = F_X'''(0) = 0$.
4. **Coherence-Sensitive Davies Qutrit over $\mathbb{Q}[\sqrt{4705}]$ (`Eqs. 359–426, 1120–1194`):**
   - Verified 3-4-5 couplings ($\cos\vartheta=3/5, \sin\vartheta=4/5, r=2/5, \varepsilon=1/40$), Gibbs state $(5/9, 2/9, 2/9)$, minimum eigenvalue $71/360 > 0$, exact closed-form Laplace moments at 4 rational poles, exact slow residue $A_2(0,0) = 2\sqrt{4705}/14115$, and exact counting-darkness eigenvalue $\mathcal{L}_{s_{\mathrm{c}},s_{\mathrm{h}}}(Y_y) = -Y_y$ for imaginary coherence $Y_y$.

## Constructive Zero-Axiom Lean 4.36.0 Proof (`HiddenRelaxationHeat.lean`)

- `20` public `theorem`s verified under `lean -DwarningAsError=true` with `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`.
- Highlights: constructive eigenvector annihilator `eigenvec_row2_exact` under arbitrary characteristic root $\lambda^2 - S\lambda + P = 0$, projector orthogonality jet identities (`fx_zeroth_and_first_vanish`, `fx_third_order_exact`, `fx_fourth_order_reduced`), two-direction cancellation (`two_direction_cancel_f2`), Davies 3-4-5 qutrit discriminant & $A_2^2 = 4/42345$, universal counting darkness `qutrit_imag_coh_jump_vanishes`, and dephasing positivity `qutrit_dephasing_denom_pos`.
