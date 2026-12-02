# Low-Energy Black Holes Coupled to a CFT: Double-Trumpet Welding Factorization, Sharp Wormhole Existence Threshold $\tilde{E}_{\mathrm{CFT}} < -c/48$, Liouville $1/c$ Matching, and Open-Channel Primary Positivity

## Original Author Attribution & Provenance

- **Source paper:** Ahmed Almheiri, Bingxin Lao & Juan Maldacena, *"The low energy limit of black holes coupled to a conformal field theory"*, [arXiv:2611.35086](https://arxiv.org/abs/2611.35086) (2026).
- **Original authors' core results (strictly credited to Almheiri, Lao & Maldacena):**
  - The $\mathrm{B + CFT = BCFT}$ conjecture identifying the low-energy near-extremal black hole coupled to a 2D CFT bath with a conformal boundary state whose Affleck–Ludwig boundary entropy is set by $S_0$.
  - Conformal-welding quadratic actions on the disk and double trumpet, 3-character factorization (eq. 1564), finite-$c$ Liouville amplitude $A(h,c)$ and $1/c$ light-operator check (eqs. 1591, 1614, 1627), torus traversable-wormhole saddle $\kappa_* = \ell$ and open-closed duality (eqs. 1800–1826, 1871), Collier–Mazáč–Rastelli gap window, and Standard Model magnetic black hole scale hierarchy (Section 5).

## Our Formally Verified Exact Algebraic Theorems & Sharp Phase Boundaries (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal Double-Trumpet Conformal-Welding Determinant Factorization (`welding_determinant_factorization_universal`):**
   Setting $x = q_L^n$, $y = q_R^n$, $z = q_\kappa^n \in (0, 1)$, we prove the exact polynomial identity
   $$(1-x)(1-yz)(1-y)(1-xz) - (1-x)^2(1-y)^2 z = (1-x)(1-y)(1-z)(1-xyz),$$
   yielding $a_{L,n} a_{R,n} - b_n^2 = \frac{(1-x)(1-y)(1-z)}{1-xyz} > 0$, simultaneously establishing strict convexity of the coupled Gaussian reparametrization integral and exact cancellation of $(1 - q_0^n)^{-1}$ into $\chi_h(q_L)\chi_h(q_R)\chi_h(q_\kappa)$.
2. **Global Algebraic Optimality of $\kappa_* = \ell$ & Sharp Wormhole Existence Threshold $\tilde{E}_{\mathrm{CFT}} < -c/48$ (`torus_wormhole_global_max_at_kappa_eq_l`, `torus_wormhole_sharp_existence_threshold_c_over_48`, `torus_wormhole_strict_causality_from_casimir_bound`):**
   - Exact calculus-free global optimality identity:
     $$\frac{1}{\ell} - \left(-\frac{1}{\kappa} + \frac{4}{\kappa+\ell}\right) = \frac{(\kappa - \ell)^2}{\ell \kappa (\kappa + \ell)} \ge 0$$
     with equality **iff** $\kappa = \ell$.
   - **Sharp quantitative resolution of Section 3.3 (eq. 1823):** For the finite-temperature wormhole saddle $\frac{c}{24} + \frac{2\kappa^2}{(\kappa+\ell)^2}\tilde{E}_{\mathrm{CFT}}(\tilde\beta) = 0$, we prove the **exact necessary and sufficient existence threshold**: a positive wormhole saddle $\kappa_* > 0$ exists **iff** $\tilde{E}_{\mathrm{CFT}} < -c/48$ (strictly below $1/4$ of the vacuum Casimir energy $-c/12$). Writing $\tilde{E}_{\mathrm{CFT}} = -\frac{c}{12}(1-\delta)$, the saddle exists iff $\delta < 3/4$ with closed form $\kappa_*/\ell = \frac{1}{2\sqrt{1-\delta}-1}$, and whenever $\tilde{E}_{\mathrm{CFT}} \ge -c/12$ any saddle automatically satisfies strict boundary causality $\kappa_* \ge \ell$.
3. **Exact Liouville Pole $h_c = \frac{1}{2} + \frac{\mathfrak{b}^2}{4}$, $1/c$ Matching Polynomial & Sharp $c \ge 25$ Convergence (`liouville_pole_hc_and_one_over_c_matching`, `cylinder_b_integral_sharp_c25_threshold`):**
   - Exact pole identity $h_c = Q^2/4 - 1/(4\mathfrak{b}^2) = \frac{1}{2} + \frac{\mathfrak{b}^2}{4} \in (1/2, 3/4)$ for all $c > 25$.
   - Exact algebraic derivation of the $1/c$ matching numerator $(2h-1) + \frac{2h(h-1)}{2h-1} = \frac{6h^2 - 6h + 1}{2h-1}$ (eqs. 1614/1627), plus exact rational localization of its sign-flip root $h_* = \frac{3+\sqrt{3}}{6} \in (0.7886, 0.7887)$.
   - Exact sharp large-$b$ convergence threshold $-\frac{c}{24} + \frac{1}{24} + 1 = -\frac{c-25}{24} \le 0 \iff c \ge 25$ (with $b^{-3/2}$ convergence at $c = 25$).
4. **Exact Open-Channel Primary Multiplicity Identity & Unconditional Unitarity (`open_channel_primary_second_difference_exact`):**
   Proved that eq. (1871) reduces to the exact second difference of the integer partition function, $N_r = p(r) - 2p(r-1) + p(r-2) \ge 0$ (verified up to $r = 40$ in Python and $r = 2 \dots 12$ axiom-free in Lean: $[1,0,1,0,2,0,3,1,4,2,7]$), certifying that the first odd-weight open-channel Virasoro primary appears at $r = 9$.
5. **Exact Collier–Mazáč–Rastelli $1/c$ Gap Window Roots & Magnetic BH Window Criterion (`boundary_entropy_gap_window_exact_quadratic`):**
   Certified that $2 - 24/c > (c-1)/24 \iff c^2 - 49c + 576 < 0$ (discriminant $97$), with exact roots $c_\pm = \frac{49 \pm \sqrt{97}}{2}$ bracketed in $(19.575, 19.576)$ and $(29.424, 29.425)$, plus the exact magnetic black hole CFT-dominated window criterion $\rho = \frac{c r_c}{6\phi_{r,\mathrm{phys}}} > 1$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_bh_bcft_low_energy_sharp.py`](src/verify_bh_bcft_low_energy_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 61f6e47adabfbb56`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/BHBCFTLowEnergySharp.lean`](lean/BHBCFTLowEnergySharp.lean) — 8 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`2` axiom-free).
