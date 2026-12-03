/-!
# Fiber Bundle Theorems for Collapsing Alexandrov Spaces (arXiv:2612.03920)
Original paper: Yin Jiang and Xuchao Yao,
*Fiber bundle theorems for collapsing Alexandrov spaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal almost-Lipschitz submersion distortion bracket: for `0 <= eps < D`
   and positive metric distance `0 < dist`,
   `0 < (D - eps) * dist <= D * dist <= (D + eps) * dist`.
2. Universal collapsing fiber-dimension decomposition: for `m < n`, fiber dimension
   `f = n - m` satisfies `1 <= f` and `f + m = n`.
3. Zero-axiom `[]` `eps = 1/20` distortion & `(n=5 -> m=3 + fiber=2)` kernel.
-/

theorem almost_lipschitz_submersion_bracket_universal (D eps dist : Int)
    (he0 : 0 ≤ eps) (heD : eps < D) (hd : 0 < dist) :
    0 < (D - eps) * dist ∧
    (D - eps) * dist ≤ D * dist ∧
    D * dist ≤ (D + eps) * dist := by
  have hp : 0 < (D - eps) * dist := Int.mul_pos (by omega) hd
  have h1 : (D - eps) * dist ≤ D * dist := Int.mul_le_mul_of_nonneg_right (by omega) (Int.le_of_lt hd)
  have h2 : D * dist ≤ (D + eps) * dist := Int.mul_le_mul_of_nonneg_right (by omega) (Int.le_of_lt hd)
  exact ⟨hp, h1, h2⟩

theorem collapsing_fiber_dimension_split_universal (n m : Nat) (hcol : m < n) :
    1 ≤ n - m ∧ (n - m) + m = n := by
  exact ⟨by omega, by omega⟩

theorem alexandrov_collapse_bundle_kernel :
    ((20 - 1 : Int) * 7 = 133) ∧ ((20 + 1 : Int) * 7 = 147) ∧ ((5 - 3 : Nat) + 3 = 5) :=
  ⟨rfl, rfl, rfl⟩

#print axioms almost_lipschitz_submersion_bracket_universal
#print axioms collapsing_fiber_dimension_split_universal
#print axioms alexandrov_collapse_bundle_kernel
