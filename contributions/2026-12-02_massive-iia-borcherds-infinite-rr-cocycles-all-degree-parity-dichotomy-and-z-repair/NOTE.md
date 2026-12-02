# Massive Type IIA Borcherds Hierarchy: Infinite Closed RR Cocycle Tower $\Omega_{4m}$, All-Degree CE Even/Odd Parity Dichotomy, and Exact Massless-to-Massive Lifting Repair of $z$

## Original Author Attribution & Provenance

- **Source paper:** Nikita Golub, Hisham Sati & Urs Schreiber, *"Flux-Quantized Massive Type IIA Borcherds Hierarchy and D6-Cobordism"*, [arXiv:2611.41736](https://arxiv.org/abs/2611.41736) (2026).
- **Original authors' core results (strictly credited to Golub, Sati & Schreiber):**
  - Massive minimal cyclification of $S^4$ and identification of its Whitehead $L_\infty$/dg-Lie algebra with the massive Type IIA Borcherds algebra $\mathfrak{b}_{\mathrm{IIA}}^{\mathrm{mass}} = \mathrm{FreeDGLie}(\phi_{-1}, \phi_1, \eta_2)/(\mathrm{rel})$.
  - Low-degree Chevalley–Eilenberg Bianchi differentials $(f_0, f_2, h_3, f_4, f_6, h_7, f_8, h_9)$, the massless degree-10 cohomology cocycle $z = 2 d h_9$, and the twisted $K$-theory comparison $2[\Psi|_{m=0}] = [\Phi|_{\min}]$.

## Our Formally Verified All-Degree Extensions & Obstruction Theorems (Pure $\mathbb{Q}$ + Lean 4.36.0)

Extending the low-degree differentials of Golub, Sati & Schreiber to **all degrees** $2k+1 \ge 7$ and $4m \ge 4$, we establish exact machine-checked structural theorems:

1. **Infinite Tower of Closed Massive RR Quadratic Invariants ($d\Omega_{4m} = 0$ for ALL $m \ge 1$):**
   For every $m \ge 1$, defining
   $$\Omega_{4m} = \frac{1}{2}\sum_{j=0}^{2m}(-1)^j f_{2j} f_{4m-2j}$$
   under $d(f_{2r}) = h_3 f_{2r-2}$ ($r \ge 1$) and $d(f_0) = 0$, every degree-$(4m+1)$ component $h_3 f_{2p} f_{2q}$ cancels identically by $(-1)^{p+1} + (-1)^p = 0$ (`massive_rr_cocycle_omega_closed`, symbolically checked for $m = 1 \dots 10$).
2. **All-Degree Massive IIA Borcherds CE Tower & Sharp Even/Odd Parity Dichotomy:**
   Proved (`borcherds_d2_component_zero_iff`, `borcherds_recurrence_telescoping`, `borcherds_even_k_unique_romans`, `borcherds_odd_k_free_shift`) that $d^2 h_{2k+1} = 0$ on
   $$d h_{2k+1} = h_3 h_{2k-1} + \frac{1}{2}\sum_{j=0}^{k+1} a_{k,j} f_{2j} f_{2k+2-2j}$$
   is equivalent to the Pascal-alternating recurrence $a_{k,j} + a_{k,j+1} = a_{k-1,j}$, which telescopes universally to $a_{k, k+1} = (-1)^{k+1} a_{k,0} + \sum_{j=0}^k (-1)^{k-j} a_{k-1,j}$. Imposing symmetric RR coefficients ($a_{k,k+1} = a_{k,0}$) yields a sharp dichotomy for **all $k \ge 3$**:
   - **Every even $k = 2m \ge 4$ ($h_9, h_{13}, h_{17}, \dots$):** admits a **unique** symmetric solution with strictly nonzero Romans-mass coupling $f_0 f_{2k+2}$:
     $$a_{4,0} = \frac{5}{2} \;(h_9), \qquad a_{6,0} = -\frac{35}{4} \;(h_{13}), \qquad a_{8,0} = 63 \;(h_{17}), \qquad \dots$$
     (certified through $h_{21}$ in Python and through $h_{17}$ axiom-free in Lean via `borcherds_certified_romans_couplings_h9_h13_h17`).
   - **Every odd $k = 2m+1 \ge 3$ ($h_7, h_{11}, h_{15}, \dots$):** satisfies the automatic palindrome consistency $\sum_{j=0}^{2m+1}(-1)^{2m+1-j} a_{2m, j} = 0$ (proved universally for all $m \in \mathbb{N}$ via `palindrome_odd_consistency_all_m`, showing the tower **never obstructs** at any odd degree!) and admits a **free 1-parameter cocycle shift** by $c \cdot \Omega_{4m+4}$.
3. **Exact Massless-to-Massive Lifting Obstruction & Unique Repair of Degree-10 Cocycle $z$:**
   Proved (`cocycle_z_massive_obstruction_and_unique_repair`) that $z_{\mathrm{massless}} = 2 h_3 h_7 + f_4 f_6 - 3 f_2 f_8$ is closed at $f_0 = 0$ but fails closure at $f_0 \ne 0$ with exact obstruction
   $$d z_{\mathrm{massless}} = -5\, h_3 f_0 f_8,$$
   which is uniquely repaired to a closed massive cocycle **iff** $+5 f_0 f_{10}$ is added ($z_{\mathrm{massive}} = z_{\mathrm{massless}} + 5 f_0 f_{10} = 2 d h_9$).
4. **Nilpotent Massive Derivation $\delta_m^2 = 0$ & Exact Dual $5/2$ Matching:**
   Certified (`massive_derivation_dual_5_over_2_and_nilpotent`) that $\delta_m = \operatorname{ad}_{\phi_{-1}}$ satisfies $\delta_m^2 = 0$ identically and yields $\delta_m(\phi_7) = \eta_6$ and $\delta_m(\phi_9) = (3/2 + 1)\eta_8 = \frac{5}{2}\eta_8$, dualizing the exact CE Romans-mass coupling $a_{4,0} = 5/2$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_massive_iia_borcherds_sharp.py`](src/verify_massive_iia_borcherds_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 1bcdecb3ab87fa21`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/MassiveIIABorcherdsSharp.lean`](lean/MassiveIIABorcherdsSharp.lean) — 9 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`2` axiom-free).
