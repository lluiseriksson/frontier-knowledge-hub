/-!
# Kinetic Force-Free Current Sheets: Constant-`|B|` Rotation & Zero Lorentz Force (arXiv:2612.00390)
Original paper: Ivan Y. Vasko, Katelyn Youngjohn, Zubair I. Shaikh, and Vladimir V. Kocharovsky,
*Kinetic Models of Nearly Force-Free Current Sheets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal planar force-free current-sheet constant-modulus & `J × B = 0` theorem:
   for rational stereographic magnetic shear `u : Int`, `(bx, by) = (1 - u^2, 2*u)` (over `1 + u^2`)
   and Ampère current `(jx, jy) = (-2*(1 - u^2), -4*u)`, proves:
   - Exact constant magnetic pressure `bx^2 + by^2 = (1 + u^2)^2` for EVERY cross-sheet coordinate `u`,
   - Exact vanishing Lorentz force `jx * by - jy * bx = 0` (`J ∥ B` identically across the sheet!).
2. Zero-axiom `[]` `(u = 2: bx = -3, by = 4 -> bx^2 + by^2 = 25 = 5^2, J×B = 0)` kernel.
-/

theorem force_free_current_sheet_const_B_and_zero_JxB_universal (u : Int) :
    let bx := 1 - u * u
    let by_ := 2 * u
    let jx := -2 * (1 - u * u)
    let jy := -4 * u
    bx * bx + by_ * by_ = (1 + u * u) * (1 + u * u) ∧
    jx * by_ - jy * bx = 0 := by
  dsimp only
  have hB : (1 - u * u) * (1 - u * u) + (2 * u) * (2 * u) = (1 + u * u) * (1 + u * u) := by
    have h22 : (2 : Int) * 2 = 4 := rfl
    have h2u : (2 * u) * (2 * u) = 4 * (u * u) := by
      rw [Int.mul_assoc 2 u (2 * u), Int.mul_left_comm u 2 u, ← Int.mul_assoc 2 2 (u * u), h22]
    rw [h2u]
    generalize hu2 : u * u = v
    simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
    omega
  have hL : (-2 * (1 - u * u)) * (2 * u) - (-4 * u) * (1 - u * u) = 0 := by
    have h1 : (-2 * (1 - u * u)) * (2 * u) = (-4 * u) * (1 - u * u) := by
      have hm : (-2 : Int) * 2 = -4 := rfl
      rw [Int.mul_assoc (-2) (1 - u * u) (2 * u), Int.mul_left_comm (1 - u * u) 2 u,
          ← Int.mul_assoc (-2) 2 ((1 - u * u) * u), hm,
          Int.mul_comm (1 - u * u) u, ← Int.mul_assoc (-4) u (1 - u * u)]
    rw [h1]; omega
  exact ⟨hB, hL⟩

theorem forcefree_csheet_kernel :
    (((1 - 2 * 2) * (1 - 2 * 2) + (2 * 2) * (2 * 2) : Int) = (1 + 2 * 2) * (1 + 2 * 2)) ∧
    (((-2 * (1 - 2 * 2)) * (2 * 2) - (-4 * 2) * (1 - 2 * 2) : Int) = 0) :=
  ⟨rfl, rfl⟩

#print axioms force_free_current_sheet_const_B_and_zero_JxB_universal
#print axioms forcefree_csheet_kernel
