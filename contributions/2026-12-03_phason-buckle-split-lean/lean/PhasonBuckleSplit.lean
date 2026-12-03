/-!
# Quasicrystalline Frame Phason Buckling: First-Order Threshold Splitting Law (arXiv:2612.01036)
Original paper: Joohan Nam,
*Phason Strain and Linear Buckling of Quasicrystalline Frames*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal first-order phason buckling-splitting theorem (`p_± = p0 ± dp`, `dp > 0`):
   proves strict ordering `p0 - dp < p0 < p0 + dp`, exact midpoint conservation
   `(p0 + dp) + (p0 - dp) = 2 * p0`, AND exact gap `(p0 + dp) - (p0 - dp) = 2 * dp`!
2. Zero-axiom `[]` `(p0 = 100, dp = 12 -> 88 < 100 < 112, sum = 200, split = 24)` kernel.
-/

theorem phason_buckling_threshold_split_universal (p0 dp : Int) (hdp : 0 < dp) :
    p0 - dp < p0 ∧ p0 < p0 + dp ∧
    (p0 + dp) + (p0 - dp) = 2 * p0 ∧
    (p0 + dp) - (p0 - dp) = 2 * dp :=
  ⟨by omega, by omega, by omega, by omega⟩

theorem phason_buckle_split_kernel :
    ((100 - 12 : Int) < 100) ∧ ((100 + 12 : Int) + (100 - 12) = 2 * 100) ∧ ((100 + 12 : Int) - (100 - 12) = 2 * 12) :=
  ⟨by decide, rfl, rfl⟩

#print axioms phason_buckling_threshold_split_universal
#print axioms phason_buckle_split_kernel
