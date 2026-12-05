# Cycle #443 — *Local ground-state stability under distant perturbations and weak errors in long-range quantum systems* (`arXiv:2612.06286`)

- **Authors:** Ángela Capel, Tim Möbus, Kai Schmidt-Brauns
- **Domain:** `quant-ph` / `math-ph`
- **OV Check:** `OV=0` (staged `..\papers\2612_06286\main_v4.tex`)

## Core Technical Highlights Audited & Verified (`Q`, `Z`, zero floats)
1. **Theorems I, II, III Exponent Hierarchy (`eq:main-exponents`, `eq:intro`, `ex:circuit-size`, `eq:weak-parent-fixed`):**
   - Verified exact weak-error exponents $\frac{\alpha - D(D+1)}{2\alpha}$ (Theorem I frustration-free / $d_g=d_o=0$), $\frac{\alpha - 2D}{2(\alpha - D)}$ (Theorem II product/circuit for $\alpha > 2D$), and $1$ (Theorem III weak background coupling $\sup_i \sum_j C_{ij} \le \kappa\Delta < \Delta$), confirming $0 < \mathrm{exp}_{\mathrm{I}} \le \mathrm{exp}_{\mathrm{II}} < 1/2 < 1$ across $D \in \{1,2,3\}$.
2. **Long-Range Polarized XXZ Ferromagnet (`prop:xxz`, `ex:xxz-positive`, `ex:xxz-crossing`):**
   - Verified exact $4 \times 4$ singlet-projector + Ising decomposition $k_{ij} = J_{ij}(P^-_{ij} + \frac{\eta-1}{4}(I - Z_i Z_j)) \succeq 0$ over pure $\mathbb{Q}$, exact eigenvalues $\{0^2, \frac{\eta-1}{2}J, \frac{\eta+1}{2}J\}$, 3-qubit non-commutativity $[k_{12}, k_{23}] \neq 0$, and the exact variational trial crossing bound $M_c \in [\Delta, \Delta + \frac{\eta}{2}\sum_{j\neq x} J_{xj}]$.
3. **Counterexamples & Exact Optimality Witnesses (`ex:soft`, `ex:dimers`, `rem:impurity-uniformity`, `prop:weak-sharpness`):**
   - **Soft local gap (`ex:soft`):** Verified exact $8 \times 8$ controlled cyclic permutation unitary $U_i$ ($U_i^* U_i = I$, $P_{c_i}=Q_{c_i}$, $P_{a_i}P_{b_i}=Q_{a_i}Q_{b_i}$) and local ball spectrum $\{0^3, J_i, \Delta^3, \Delta+J_i\}$ with vanishing local gap $\min(\Delta, J_i) \to 0$ yet fixed global gap $\Delta$.
   - **Locally frustrated dimers (`ex:dimers`):** Verified $4 \times 4$ pair eigenvalues $1 \pm \sqrt{1+t^2}, 1 \pm t$ at Pythagorean $t \in \{3/4, 5/12\}$ plus the coarse pair-index distance inequality $1+\dist_1(A,X) \le 2(1+\dist_1(\widehat{A},\widehat{X}))$.
   - **Anchored impurity without tail bound (`rem:impurity-uniformity`):** Constructed exact rational coupling $b_R = 3/8 \in (0,1]$ yielding exact ground eigenvalue $-9/8 < -1 < 0$ in the $|1_x\rangle$ sector and trace distance $\|\sigma_{\{x\}} - \Pi_{\{x\}}\|_1 = 2$ for every distance $R$.
   - **Single-spin sharpness (`prop:weak-sharpness`):** Verified exact Bloch vector $(3/5, 0, 4/5)$ and trace-norm squared $2/5 = 2(1 - b_z)$ at $(\Delta=4, b=3/2)$, lattice-box distance range $[R, (D+1)R]$, and excess-energy norm $2\sqrt{E_{\mathrm{ex}}/\Delta}$.

## Verification Summary
- Pure-stdlib zero-float verifier: `verify_long_range_ground_state_stability.py` (`python -W error`, `OVERALL: ALL PASS`)
- Lean 4.36.0 formalization: `LongRangeGroundStateStability.lean` (20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`)
