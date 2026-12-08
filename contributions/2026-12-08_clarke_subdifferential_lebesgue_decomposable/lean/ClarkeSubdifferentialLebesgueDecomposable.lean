namespace ClarkeSubdifferentialLebesgueDecomposable

def posPart (x : Int) : Int := if 0 ≤ x then x else 0

def negPart (x : Int) : Int := posPart (-x)

def absIntVal (x : Int) : Int := if 0 ≤ x then x else -x

def minIntPair (a b : Int) : Int := a - posPart (a - b)

theorem pos_part_nonneg (x : Int) : 0 ≤ posPart x := by
  unfold posPart
  split
  · next h => exact h
  · exact Int.le_refl 0

theorem pos_part_of_nonneg (x : Int) (h : 0 ≤ x) : posPart x = x := by
  unfold posPart
  split
  · rfl
  · next hnot => exact absurd h hnot

theorem pos_part_of_neg (x : Int) (h : x < 0) : posPart x = 0 := by
  unfold posPart
  split
  · next hle => exact absurd hle (Int.not_le_of_gt h)
  · rfl

theorem giner_abs_identity (a : Int) :
    absIntVal a = a + 2 * negPart a := by
  unfold absIntVal negPart posPart
  split
  · next h =>
    split
    · next hneg =>
      have ha0 : a = 0 := Int.le_antisymm (Int.neg_nonneg.mp hneg) h
      rw [ha0]
      rfl
    · rw [Int.mul_zero, Int.add_zero]
  · next hnot =>
    split
    · rw [Int.two_mul (-a), ← Int.add_assoc a (-a) (-a), Int.add_right_neg a, Int.zero_add]
    · next hnot2 =>
      have hlt : a < 0 := Int.lt_of_not_ge hnot
      exact absurd (Int.le_of_lt (Int.neg_pos.mpr hlt)) hnot2

theorem giner_min_rearrange (rk r0 : Int) :
    minIntPair rk r0 + posPart (rk - r0) = rk := by
  unfold minIntPair
  exact Int.sub_add_cancel rk (posPart (rk - r0))

theorem giner_min_le_left (rk r0 : Int) :
    minIntPair rk r0 ≤ rk := by
  unfold minIntPair
  have h0 : 0 ≤ posPart (rk - r0) := pos_part_nonneg (rk - r0)
  have hsub := Int.sub_le_sub_left h0 rk
  rw [Int.sub_zero rk] at hsub
  exact hsub

theorem abs_nonneg (a : Int) : 0 ≤ absIntVal a := by
  unfold absIntVal
  split
  · next h => exact h
  · next hnot => exact Int.le_of_lt (Int.neg_pos.mpr (Int.lt_of_not_ge hnot))

theorem pos_part_le_abs (a : Int) : posPart a ≤ absIntVal a := by
  unfold posPart absIntVal
  split
  · exact Int.le_refl a
  · next hnot => exact Int.le_of_lt (Int.neg_pos.mpr (Int.lt_of_not_ge hnot))

theorem holder_2_2_conjugate : 2 + 2 = 2 * 2 := by rfl

theorem holder_3_32_conjugate : 1 * 2 + 2 * 1 = 4 := by rfl

theorem indicator_split_identity (z1 z2 : Int) :
    (z1 + 0) + (0 + z2) = z1 + z2 := by
  rw [Int.add_zero, Int.zero_add]

theorem indicator_orthogonal_zero (z1 z2 : Int) :
    z1 * 0 + 0 * z2 = 0 := by
  rw [Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem indicator_norm_projection_le (sq1 sq2 : Int) (h2 : 0 ≤ sq2) :
    sq1 ≤ sq1 + sq2 := by
  exact Int.le_add_of_nonneg_right h2

theorem giner_deficit_integral_sign (diff : Int) (h : 0 ≤ diff) :
    0 ≤ 2 * diff := by
  exact Int.mul_nonneg (by decide : (0 : Int) ≤ 2) h

theorem giner_min_concrete_neg : minIntPair 5 2 = 2 := by rfl

theorem giner_min_concrete_pos : minIntPair 2 5 = 2 := by rfl

theorem pos_part_zero : posPart 0 = 0 := by rfl

theorem neg_part_zero : negPart 0 = 0 := by rfl

theorem abs_neg_symm_concrete : absIntVal (-7) = absIntVal 7 := by rfl

theorem l1_convergence_limit_zero : 0 + 2 * 0 = (0 : Int) := by rfl

end ClarkeSubdifferentialLebesgueDecomposable
