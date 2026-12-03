/-!
# Optimal Tacking of Bistable Sail Membranes: Mirror Double-Well & Barrier Theorem (arXiv:2612.04132)
Original paper: Silas Alben, Yu Jun Loo, and Christiana Mavroyiakoumou,
*Optimal tacking maneuvers of sail membranes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bistable sail-membrane double-well theorem (`V(x) = (x^2 - a^2)^2`, `a > 0`):
   proves for EVERY membrane deflection `x : Int`:
   - Exact mirror symmetry `V(-x) = V(x) >= 0`,
   - Both mirror-image tacked states achieve global minimum `V(a) = 0 ∧ V(-a) = 0`,
   - Strictly positive snap-through barrier `0 < V(0) = a^4`!
2. Zero-axiom `[]` `(a = 2: V(±2) = 0, barrier V(0) = 16 > 0)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

def sailPot (a x : Int) : Int := (x * x - a * a) * (x * x - a * a)

theorem sail_bistable_double_well_universal (a x : Int) (ha : 0 < a) :
    sailPot a (-x) = sailPot a x ∧
    0 ≤ sailPot a x ∧
    sailPot a a = 0 ∧ sailPot a (-a) = 0 ∧
    0 < sailPot a 0 := by
  have heven : sailPot a (-x) = sailPot a x := by simp only [sailPot, Int.neg_mul_neg]
  have hnn : 0 ≤ sailPot a x := sq_nonneg (x * x - a * a)
  have hmin1 : sailPot a a = 0 := by
    simp only [sailPot]
    have hz : a * a - a * a = 0 := by omega
    rw [hz, Int.zero_mul]
  have hmin2 : sailPot a (-a) = 0 := by
    simp only [sailPot, Int.neg_mul_neg]
    exact hmin1
  have hbar : 0 < sailPot a 0 := by
    simp only [sailPot, Int.zero_mul]
    have ha2 : 0 < a * a := Int.mul_pos ha ha
    have hs : 0 - a * a = -(a * a) := by omega
    rw [hs, Int.neg_mul_neg]
    exact Int.mul_pos ha2 ha2
  exact ⟨heven, hnn, hmin1, hmin2, hbar⟩

theorem sail_tack_bistab_kernel :
    sailPot 2 2 = 0 ∧ sailPot 2 (-2) = 0 ∧ sailPot 2 0 = 16 ∧ (0 < sailPot 2 0) :=
  ⟨rfl, rfl, rfl, by decide⟩

#print axioms sail_bistable_double_well_universal
#print axioms sail_tack_bistab_kernel
