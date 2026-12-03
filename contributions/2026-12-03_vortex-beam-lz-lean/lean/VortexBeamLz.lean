/-!
# Flat-to-Vortex Beam Transformer: Transverse Angular-Momentum Antisymmetry (arXiv:2612.04260)
Original paper: S. Bernal, D. Abell, B. Beaudoin, M. Bermudez, I. Haber, and L. Pocher,
*Design of a flat-to-vortex beam transformer with strong space charge and measurement of angular momentum*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal beam canonical angular-momentum theorem (`Lz = x * py - y * px`):
   for ANY transverse phase-space coordinates `(x, y, px, py, k : Int)`, proves:
   - Exact mirror antisymmetry `(y * px - x * py) = -(x * py - y * px)`,
   - Exact radial-scaling linearity `(k * x) * py - (k * y) * px = k * (x * py - y * px)`,
   - Zero-vorticity criterion `x * py - y * px = 0 ↔ x * py = y * px`!
2. Zero-axiom `[]` `(vortex ray (3, 2), p = (-2, 3) -> Lz = 13; collinear (4, 1), p = (8, 2) -> Lz = 0)` kernel.
-/

theorem vortex_beam_angular_momentum_antisym_universal (x y px py k : Int) :
    y * px - x * py = -(x * py - y * px) ∧
    (k * x) * py - (k * y) * px = k * (x * py - y * px) ∧
    (x * py - y * px = 0 ↔ x * py = y * px) := by
  have hsc : (k * x) * py - (k * y) * px = k * (x * py - y * px) := by
    rw [Int.mul_assoc k x py, Int.mul_assoc k y px, Int.mul_sub]
  exact ⟨by omega, hsc, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem vortex_beam_lz_kernel :
    ((3 * 3 - 2 * (-2) : Int) = 13) ∧ ((4 * 2 - 1 * 8 : Int) = 0) :=
  ⟨rfl, rfl⟩

#print axioms vortex_beam_angular_momentum_antisym_universal
#print axioms vortex_beam_lz_kernel
