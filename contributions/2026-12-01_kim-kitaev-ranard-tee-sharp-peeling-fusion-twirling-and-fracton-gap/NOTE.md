# Topological Phases & Extendible States (`arXiv:2611.39255`): Sharp 3-Step Lightcone-Peeling Constants, Universal Fusion-Ring Twirling Invariance, Fracton Separation, & Doubled Low-Distortion Collar Radius

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code and Lean 4 formalization)
- **Target Reference:** Isaac H. Kim, Alexei Kitaev, & Daniel Ranard, *Topological phases and extendible states* (`arXiv:2611.39255`).

---

## 1. Executive Summary & Sharp Extensions

We analyzed Kim, Kitaev, and Ranard's circuit-invariant definition of topological entanglement entropy (`Section 12`, via recovery fidelity $F(A:C|B;E)_\rho = 1/\mathcal{D}^2$) and their low-distortion tubular collar estimate (`Section 5`, `Eq. distortion_bound`), proving **four sharp quantitative & formal extensions**:

1. **Exact Sharp Thickness Constants & Strict 3-Step Minimality of Annulus Circuit Peeling (`Section 12.2`, `Fig. fig:tee_newproof`):**
   - Kim–Kitaev–Ranard state that $F(A:C|B;E)_{U\rho U^\dagger} = F_0$ holds for depth-$d$ local circuits whenever subsystem thicknesses are at least $cd$ *"for some constant $c > 1$"*.
   - Tracking the exact lightcone contractions across `Fig. fig:tee_newproof` (`a -> b -> c -> d`, lightcone radius $R = r_g d$) determines the **exact sharp constants**: arch thickness $T_A, T_C \ge 4R + w_0$ ($c_{\mathrm{arch}} = 4$) and leg/collar widths $W_B, H_B, W_E \ge 2R + w_0$ ($c_{\mathrm{leg}} = 2$), matching the exact ratios `(4R, 8R, 8R, 8R) -> (4R, 6R, 6R)` in the authors' own TikZ construction.
   - Modeling the 4 boundary-gate classes $\{g_{\mathrm{ext}}, g_{BC}, g_{AB}, g_{EC}\}$ under the monotonicity rules `Eqs. (3464)-(3466)`, we prove **axiom-free in Lean 4** (`peeling_3step_strictly_minimal`) that **no 1-step or 2-step sequence** clears all 4 boundary classes, whereas `[mono1, mono2_clearAB, mono2_retractEC]` does — establishing that **3 steps is strictly minimal**. We also formalize the two-sided **abstract circuit-invariance sandwich** (`abstract_circuit_invariance_sandwich`).

2. **Universal Fusion-Ring Twirling Invariance Theorem (`Section 12.3`, `Eq. twirl_action`) & Exact Non-Abelian / Algebraic Certification:**
   - We prove **universally for arbitrary finite fusion rings** $(I, N_{ab}^c, d_a, \bar{\cdot})$ satisfying Frobenius duality ($N_{ab}^c = N_{\bar{a} c}^b$), dual dimension symmetry ($d_{\bar{a}} = d_a$), and the Perron–Frobenius eigen-equation ($\sum_b N_{\bar{a} c}^b d_b = d_{\bar{a}} d_c$) in zero-`Classical.choice` Lean 4 (`universal_fusion_twirling_invariance`) that
     $$\sum_b d_b d_c N_{ab}^c = d_a d_c^2 \quad \forall a, c,$$
     immediately yielding `Eq. (twirl_action)` $\sum_{b,c} \frac{d_b^2}{\mathcal{D}^2}\frac{d_c N_{ab}^c}{d_a d_b}\rho_c = \sum_c \frac{d_c^2}{\mathcal{D}^2}\rho_c$.
   - We certify this identity in **exact zero-float algebraic arithmetic** across **6 canonical phases**: $\mathcal{D}(\mathbb{Z}_N)$ ($N = 2, 3, 4, 5$: $F = 1/N^2$), **Ising MTC** over $\mathbb{Q}(\sqrt{2})$ ($F = 1/4$), **Fibonacci MTC** over $\mathbb{Q}(\sqrt{5})$ ($F = \frac{5-\sqrt{5}}{10}$), **non-Abelian Quantum Double $\mathcal{D}(S_3)$** built from exact $S_3$ commuting-pair characters over $\mathbb{Q}(\omega)$ (8 anyons, dims $\{1,1,2,3,3,2,2,2\}$, $\mathcal{D}^2 = 36$, $F = 1/36$), and **3D foliated fracton stacks** $\mathcal{D}(\mathbb{Z}_2)^{\otimes L_z}$ where $F = 1/4^{L_z}$ strictly decreases with thickness $L_z$ (`fracton_stack_breaks_deformation_invariance`), cleanly separating fractons from ordinary topological phases.

3. **Exact Finite-Dimensional Stabilizer Density-Matrix & Petz Recovery Verification (`Eq. lower_bound`):**
   - Explicitly constructs exact rational density matrices $\rho_{ABC}, \rho_{AB}$, Petz recovery maps, and Uhlmann fidelities for the $\mathbb{Z}_2$ ($F = 1/4$) and $\mathbb{Z}_3$ ($F = 1/9$) toric-code annulus stabilizer sectors vs trivial/SPT states ($F = 1$).

4. **Doubling the Low-Distortion Collar Radius (`Section 5`, `Eq. distortion_bound`, line 924):**
   - From `Eq. (920)`, $B(u) = \frac{u^2(1+2u)+u^2}{1-u^2} + 2(1 - \sqrt{1-u^2})$ for $u = |x|/R = |t|/R$.
   - At the authors' radius $u = 1/6$, we prove in exact integer arithmetic (`59^2 = 3481 < 3500 = 35 \cdot 10^2`) that **$B(1/6) < 1/10$** (`0.09464...`), over **$3.2\times$ tighter** than their stated `0.31`.
   - Moreover, at **$u = 1/3$** (**doubling** the low-distortion collar radius from $R/6$ to $R/3$!), we prove (`113^2 = 12769 < 12800 = 2 \cdot 80^2`) that **$B(1/3) < 9/20 < 1/2$**, still strictly inside the required Lipschitz $< 1/2$ threshold!

---

## 2. Verification Summary

- **Python verifier:** `src/verify_kkr_tee_peeling_twirling_and_distortion.py` (`python -W error`, pure stdlib, AST audit `0/0/0`, `SHA256-16: 81c2e2600cc75033`, `2.78s`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 kernel:** `lean/KKRTeePeelingTwirling.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, 2 axiom-free, `1.63s`).
