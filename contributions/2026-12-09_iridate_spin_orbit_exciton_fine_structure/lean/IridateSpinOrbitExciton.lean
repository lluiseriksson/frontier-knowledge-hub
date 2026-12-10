-- IridateSpinOrbitExciton.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09994

namespace IridateSpinOrbitExciton

def centroidNum (eA e1 e2 e0 : Int) : Int := eA + e1 + e2 - 3 * e0

def trigonalNum (eA e1 e2 : Int) : Int := e1 + e2 - 2 * eA

def hEffSumCleared (delta1 deltaTA : Int) : Int :=
  (3 * delta1 + deltaTA) + (3 * delta1 - 2 * deltaTA) + (3 * delta1 + deltaTA)

def shapley3Num (v1 v2 v3 v12 v13 v23 v123 v0 : Int) (i : Int) : Int :=
  if i = 1 then
    2 * (v1 - v0) + (v12 - v2) + (v13 - v3) + 2 * (v123 - v23)
  else if i = 2 then
    2 * (v2 - v0) + (v12 - v1) + (v23 - v3) + 2 * (v123 - v13)
  else
    2 * (v3 - v0) + (v13 - v1) + (v23 - v2) + 2 * (v123 - v12)

theorem hEff_trigonal_traceless (delta1 deltaTA : Int) :
    hEffSumCleared delta1 deltaTA = 9 * delta1 := by
  dsimp [hEffSumCleared]
  rw [Int.sub_eq_add_neg]
  have h2ta : deltaTA + (-(2 * deltaTA) + deltaTA) = 0 := by
    have h21 : (2 : Int) = 1 + 1 := rfl
    rw [h21, Int.add_mul, Int.one_mul, Int.neg_add]
    have ha : deltaTA + (-deltaTA + -deltaTA + deltaTA) =
        (deltaTA + -deltaTA) + (-deltaTA + deltaTA) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_left_neg, Int.add_zero]
  have h9 : 3 * delta1 + 3 * delta1 + 3 * delta1 = 9 * delta1 := by
    rw [← Int.add_mul, ← Int.add_mul]
    have c : (3 : Int) + 3 + 3 = 9 := rfl
    rw [c]
  have hall : 3 * delta1 + deltaTA + (3 * delta1 + -(2 * deltaTA)) + (3 * delta1 + deltaTA) =
      (3 * delta1 + 3 * delta1 + 3 * delta1) + (deltaTA + (-(2 * deltaTA) + deltaTA)) := by ac_rfl
  rw [hall, h2ta, h9, Int.add_zero]

theorem hEff_splitting_gap (delta1 deltaTA : Int) :
    (3 * delta1 + deltaTA) - (3 * delta1 - 2 * deltaTA) = 3 * deltaTA := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : 3 * delta1 + deltaTA + (-(3 * delta1) + 2 * deltaTA) =
      (3 * delta1 + -(3 * delta1)) + (deltaTA + 2 * deltaTA) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]
  have h3 : deltaTA + 2 * deltaTA = 3 * deltaTA := by
    have h12 : 1 * deltaTA + 2 * deltaTA = (1 + 2) * deltaTA := (Int.add_mul 1 2 deltaTA).symm
    have c : (1 : Int) + 2 = 3 := rfl
    rw [Int.one_mul] at h12
    rw [h12, c]
  exact h3

theorem trigonalNum_cubic_limit (e : Int) :
    trigonalNum e e e = 0 := by
  dsimp [trigonalNum]
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul, Int.sub_self]

theorem centroidNum_cubic_limit (e e0 : Int) :
    centroidNum e e e e0 = 3 * e - 3 * e0 := by
  dsimp [centroidNum]
  have h3 : (3 : Int) = 1 + 1 + 1 := rfl
  have h3e : 3 * e = e + e + e := by
    rw [h3, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [h3e]

theorem trigonal_energy_reconstruction (eA e1 e2 e0 : Int) :
    trigonalNum eA e1 e2 + 3 * (eA - e0) = centroidNum eA e1 e2 e0 := by
  dsimp [trigonalNum, centroidNum]
  have h21 : (2 : Int) = 1 + 1 := rfl
  have h31 : (3 : Int) = 1 + 1 + 1 := rfl
  have h3eA : 3 * eA = eA + eA + eA := by
    rw [h31, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [h21, Int.add_mul, Int.one_mul, Int.mul_sub, h3eA]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have ha : e1 + e2 + (-eA + -eA) + (eA + eA + eA + -(3 * e0)) =
      (eA + -eA) + (eA + -eA) + (eA + e1 + e2 + -(3 * e0)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem shapley3_efficiency (v1 v2 v3 v12 v13 v23 v123 v0 : Int) :
    shapley3Num v1 v2 v3 v12 v13 v23 v123 v0 1 +
      shapley3Num v1 v2 v3 v12 v13 v23 v123 v0 2 +
      shapley3Num v1 v2 v3 v12 v13 v23 v123 v0 3 =
      6 * (v123 - v0) := by
  dsimp [shapley3Num]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have ha : 2 * v1 + -(2 * v0) + (v12 + -v2) + (v13 + -v3) + (2 * v123 + -(2 * v23)) +
      (2 * v2 + -(2 * v0) + (v12 + -v1) + (v23 + -v3) + (2 * v123 + -(2 * v13))) +
      (2 * v3 + -(2 * v0) + (v13 + -v1) + (v23 + -v2) + (2 * v123 + -(2 * v12))) =
      (2 * v123 + 2 * v123 + 2 * v123) + (-(2 * v0) + -(2 * v0) + -(2 * v0)) +
      (2 * v1 + -v1 + -v1) + (2 * v2 + -v2 + -v2) + (2 * v3 + -v3 + -v3) +
      (v12 + v12 + -(2 * v12)) + (v13 + v13 + -(2 * v13)) + (v23 + v23 + -(2 * v23)) := by ac_rfl
  rw [ha]
  have c12 : ∀ x : Int, 2 * x + -x + -x = 0 := fun x => by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [h2, Int.add_mul, Int.one_mul, Int.add_assoc, ← Int.neg_add, Int.add_right_neg]
  have c21 : ∀ x : Int, x + x + -(2 * x) = 0 := fun x => by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [h2, Int.add_mul, Int.one_mul, Int.add_right_neg]
  have c6 : 2 * v123 + 2 * v123 + 2 * v123 + (-(2 * v0) + -(2 * v0) + -(2 * v0)) = 6 * v123 + -(6 * v0) := by
    rw [← Int.add_mul, ← Int.add_mul, ← Int.neg_add, ← Int.neg_add, ← Int.add_mul, ← Int.add_mul]
    have c : (2 : Int) + 2 + 2 = 6 := rfl
    rw [c]
  rw [c12 v1, c12 v2, c12 v3, c21 v12, c21 v13, c21 v23]
  rw [Int.add_zero, Int.add_zero, Int.add_zero, Int.add_zero, Int.add_zero, Int.add_zero]
  exact c6

theorem shapley3_null_player1 (v2 v3 v23 v0 : Int) :
    shapley3Num v0 v2 v3 v2 v3 v23 v23 v0 1 = 0 := by
  dsimp [shapley3Num]
  simp only [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem shapley_weight_sum_3 :
    2 + 1 + 1 + 2 = (6 : Int) := rfl

theorem centroidNum_monotone_excited (eA e1 e2 b2 e0 : Int) (h : e2 <= b2) :
    centroidNum eA e1 e2 e0 <= centroidNum eA e1 b2 e0 := by
  dsimp [centroidNum]
  exact Int.add_le_add_right (Int.add_le_add_left h (eA + e1)) (-(3 * e0))

theorem centroidNum_antitone_ground (eA e1 e2 g1 g2 : Int) (hg : g1 <= g2) :
    centroidNum eA e1 e2 g2 <= centroidNum eA e1 e2 g1 := by
  dsimp [centroidNum]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_left hg (by decide : (0 : Int) <= 3))) _

theorem trigonalNum_pos_when_e_above_a (eA e1 e2 : Int) (h : 2 * eA < e1 + e2) :
    0 < trigonalNum eA e1 e2 :=
  Int.sub_pos.mpr h

theorem trigonalNum_neg_when_e_below_a (eA e1 e2 : Int) (h : e1 + e2 < 2 * eA) :
    trigonalNum eA e1 e2 < 0 := by
  dsimp [trigonalNum]
  have hs := Int.sub_pos.mpr h
  have heq : 2 * eA - (e1 + e2) = 0 - (e1 + e2 - 2 * eA) := by
    rw [Int.zero_sub, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_add, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [heq] at hs
  exact Int.sub_pos.mp hs

theorem magnetic_field_zeeman_linear (h0 mu b : Int) :
    h0 - mu * b + mu * b = h0 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem specific_heat_variance_nonneg (eSq eMeanSq : Int) (h : eMeanSq <= eSq) :
    0 <= eSq - eMeanSq :=
  Int.sub_nonneg.mpr h

theorem cubic_doublet_degeneracy_gap (e : Int) : e - e = 0 := Int.sub_self e

theorem hund_rule_exchange_scale (jH sSq : Int) (hj : 0 <= jH) (hs : 0 <= sSq) :
    0 <= 2 * jH * sSq :=
  Int.mul_nonneg (Int.mul_nonneg (by decide) hj) hs

theorem jz_square_even (jz : Int) : (-jz) * (-jz) = jz * jz :=
  Int.neg_mul_neg jz jz

theorem weak_field_linear_slope_match (d : Int) : d + d = 2 * d := by
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul]

theorem soc_shift_additive (e1 e2 : Int) : e1 + e2 = e2 + e1 :=
  Int.add_comm e1 e2

theorem kubo_susceptibility_nonneg_term (m2 w : Int) (hm : 0 <= m2) (hw : 0 <= w) :
    0 <= m2 * w :=
  Int.mul_nonneg hm hw

end IridateSpinOrbitExciton
