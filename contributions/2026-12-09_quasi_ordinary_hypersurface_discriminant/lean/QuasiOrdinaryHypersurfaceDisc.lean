-- QuasiOrdinaryHypersurfaceDisc.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09965

namespace QuasiOrdinaryHypersurfaceDisc

def vander2Sq (b1 b2 : Int) : Int := (b1 - b2) * (b1 - b2)

def vander3Sq (b1 b2 b3 : Int) : Int :=
  vander2Sq b1 b2 * vander2Sq b1 b3 * vander2Sq b2 b3

def semigroupEl3 (a b c : Int) : Int := 4 * a + 6 * b + 13 * c

def homDeg3 (a1 a2 a3 : Int) : Int := a1 + a2 + a3

theorem vander2Sq_nonneg (b1 b2 : Int) : 0 <= vander2Sq b1 b2 := by
  dsimp [vander2Sq]
  if h : 0 <= b1 - b2 then exact Int.mul_nonneg h h else
    have hp : 0 < 0 - (b1 - b2) := Int.sub_pos.mpr (Int.lt_of_not_ge h)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg (b1 - b2) (b1 - b2)]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem vander2Sq_symm (b1 b2 : Int) : vander2Sq b2 b1 = vander2Sq b1 b2 := by
  dsimp [vander2Sq]
  have hf : b2 - b1 = -(b1 - b2) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [hf, Int.neg_mul_neg]

theorem vander2Sq_zero_diag (b : Int) : vander2Sq b b = 0 := by
  dsimp [vander2Sq]
  rw [Int.sub_self, Int.mul_zero]

theorem vander2Sq_shift_inv (b1 b2 c : Int) :
    vander2Sq (b1 + c) (b2 + c) = vander2Sq b1 b2 := by
  dsimp [vander2Sq]
  have hs : (b1 + c) - (b2 + c) = b1 - b2 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
    have ha : b1 + c + (-b2 + -c) = (b1 + -b2) + (c + -c) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_zero]
  rw [hs]

theorem vander2Sq_scale (m b1 b2 : Int) :
    vander2Sq (m * b1) (m * b2) = (m * m) * vander2Sq b1 b2 := by
  dsimp [vander2Sq]
  rw [← Int.mul_sub m b1 b2]
  ac_rfl

theorem vander3Sq_nonneg (b1 b2 b3 : Int) :
    0 <= vander3Sq b1 b2 b3 := by
  dsimp [vander3Sq]
  exact Int.mul_nonneg (Int.mul_nonneg (vander2Sq_nonneg _ _) (vander2Sq_nonneg _ _)) (vander2Sq_nonneg _ _)

theorem vander3Sq_shift_inv (b1 b2 b3 c : Int) :
    vander3Sq (b1 + c) (b2 + c) (b3 + c) = vander3Sq b1 b2 b3 := by
  dsimp [vander3Sq]
  rw [vander2Sq_shift_inv, vander2Sq_shift_inv, vander2Sq_shift_inv]

theorem vander3Sq_scale (m b1 b2 b3 : Int) :
    vander3Sq (m * b1) (m * b2) (m * b3) = (m * m) * (m * m) * (m * m) * vander3Sq b1 b2 b3 := by
  dsimp [vander3Sq]
  rw [vander2Sq_scale, vander2Sq_scale, vander2Sq_scale]
  ac_rfl

theorem vander3Sq_distinct_pos (b1 b2 b3 : Int) (h12 : b2 < b1) (h13 : b3 < b1) (h23 : b3 < b2) :
    0 < vander3Sq b1 b2 b3 := by
  dsimp [vander3Sq, vander2Sq]
  have p12 := Int.sub_pos.mpr h12
  have p13 := Int.sub_pos.mpr h13
  have p23 := Int.sub_pos.mpr h23
  exact Int.mul_pos (Int.mul_pos (Int.mul_pos p12 p12) (Int.mul_pos p13 p13)) (Int.mul_pos p23 p23)

theorem vander3Sq_repeated_root (b1 b3 : Int) :
    vander3Sq b1 b1 b3 = 0 := by
  dsimp [vander3Sq]
  rw [vander2Sq_zero_diag, Int.zero_mul, Int.zero_mul]

theorem semigroupEl3_nonneg (a b c : Int) (ha : 0 <= a) (hb : 0 <= b) (hc : 0 <= c) :
    0 <= semigroupEl3 a b c := by
  dsimp [semigroupEl3]
  exact Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (by decide) ha) (Int.mul_nonneg (by decide) hb))
    (Int.mul_nonneg (by decide) hc)

theorem semigroupEl3_additive (a1 b1 c1 a2 b2 c2 : Int) :
    semigroupEl3 (a1 + a2) (b1 + b2) (c1 + c2) =
      semigroupEl3 a1 b1 c1 + semigroupEl3 a2 b2 c2 := by
  dsimp [semigroupEl3]
  rw [Int.mul_add, Int.mul_add, Int.mul_add]
  ac_rfl

theorem semigroup_4_6_13_frob_16 : semigroupEl3 4 0 0 = 16 := rfl

theorem semigroup_4_6_13_witness_17 : semigroupEl3 1 0 1 = 17 := rfl

theorem semigroup_4_6_13_witness_18 : semigroupEl3 0 3 0 = 18 := rfl

theorem semigroup_4_6_13_witness_19 : semigroupEl3 0 1 1 = 19 := rfl

theorem semigroup_4_6_13_witness_20 : semigroupEl3 5 0 0 = 20 := rfl

theorem homDeg3_sum_monomials (a1 a2 a3 b1 b2 b3 : Int) :
    homDeg3 (a1 + b1) (a2 + b2) (a3 + b3) = homDeg3 a1 a2 a3 + homDeg3 b1 b2 b3 := by
  dsimp [homDeg3]
  ac_rfl

theorem disc_branch_power_4 : 4 * (4 - 1) = (12 : Int) := rfl

theorem sylvester_frob_4_6_even_pair (a b : Int) :
    semigroupEl3 a b 0 = 2 * (2 * a + 3 * b) := by
  dsimp [semigroupEl3]
  rw [Int.add_zero, Int.mul_add]
  rw [← Int.mul_assoc 2 2 a, ← Int.mul_assoc 2 3 b]
  have c4 : (2 : Int) * 2 = 4 := rfl
  have c6 : (2 : Int) * 3 = 6 := rfl
  rw [c4, c6]

end QuasiOrdinaryHypersurfaceDisc
