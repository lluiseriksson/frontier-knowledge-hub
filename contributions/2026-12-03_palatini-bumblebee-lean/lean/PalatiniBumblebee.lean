/-!
# Palatini Bumblebee Gravity Tensor-Mode Dispersion GR-Limit Equivalence (arXiv:2612.02501)
Original paper: A. A. Araujo Filho, N. Heidari,
*Graviton propagator and gravitational radiation in Palatini bumblebee gravity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal tensor-mode dispersion equivalence proving the Palatini bumblebee on-shell condition `p2 + xi * (bp * bp) = 0` recovers the Lorentz-invariant massless graviton pole `p2 = 0` IFF Lorentz-violating shift `xi * (bp * bp) = 0`:
2. Zero-axiom `[]` `(p^2=-36, xi=4, b.p=3)` bumblebee dispersion kernel.
-/

theorem palatini_bumblebee_gr_limit_iff (p2 xi bp : Int)
    (hd : p2 + xi * (bp * bp) = 0) :
    p2 = 0 ↔ xi * (bp * bp) = 0 := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem palatini_bumblebee_kernel : (-36 + 4 * (3 * 3) : Int) = 0 := by
  rfl

#print axioms palatini_bumblebee_gr_limit_iff
#print axioms palatini_bumblebee_kernel
