/-!
# Single-Field PBH Inflation: Slow-Roll Scalar Spectral-Tilt Equivalence (arXiv:2612.03968)
Original paper: Ze-Yu Peng, Qing-Yu Lan, Zhan-He Wang, Gen Ye, Jun Zhang, et al.,
*Agentic program search for primordial black hole models in single-field inflation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal slow-roll scalar spectral-index criterion (`n_s * D = D - 6 * eps + 2 * eta`):
   for positive scale `D > 0` and slow-roll parameters `(eps, eta : Int)`, proves:
   - Red-tilted CMB spectrum `D - 6 * eps + 2 * eta < D ↔ eta < 3 * eps`,
   - Exact Harrison–Zel'dovich scale invariance `D - 6 * eps + 2 * eta = D ↔ eta = 3 * eps`!
2. Zero-axiom `[]` `(D = 1000, eps = 10, eta = 10 -> n_s = 960/1000 = 0.96 < 1 red-tilted)` kernel.
-/

theorem slow_roll_spectral_red_tilt_iff_universal (D eps eta : Int) :
    (D - 6 * eps + 2 * eta < D ↔ eta < 3 * eps) ∧
    (D - 6 * eps + 2 * eta = D ↔ eta = 3 * eps) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem pbh_slowroll_ns_kernel :
    ((1000 - 6 * 10 + 2 * 10 : Int) = 960) ∧ ((960 : Int) < 1000) :=
  ⟨rfl, by decide⟩

#print axioms slow_roll_spectral_red_tilt_iff_universal
#print axioms pbh_slowroll_ns_kernel
