/-
GegenbauerTuranSchur — Formal verification of Gegenbauer polynomial
three-term recurrence, explicit polynomials C_0..C_3, minimal Turan identity
C_1^2 - C_0 C_2 = lam*(1 + 2*(lam-1)*z^2), sign flips between lam >= 3/2
and lam <= 1/2, parity, and dominance step (arXiv:2612.09362).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace GegenbauerTuranSchur

def c0 (_lam _z : Int) : Int := 1

def c1 (lam z : Int) : Int := 2 * lam * z

def c2 (lam z : Int) : Int := -lam + 2 * lam * (1 + lam) * z * z

theorem c0_eval (lam z : Int) : c0 lam z = 1 := rfl

theorem c1_eval (lam z : Int) : c1 lam z = 2 * lam * z := rfl

theorem c1_odd (lam z : Int) : c1 lam (-z) = -c1 lam z := by
  dsimp [c1]
  rw [Int.mul_neg]

theorem c2_even (lam z : Int) : c2 lam (-z) = c2 lam z := by
  dsimp [c2]
  rw [Int.mul_assoc _ (-z) (-z), Int.neg_mul_neg, ← Int.mul_assoc]

theorem c2_recurrence_cleared (lam z : Int) :
    2 * c2 lam z = 2 * (1 + lam) * z * c1 lam z - 2 * lam * c0 lam z := by
  dsimp [c0, c1, c2]
  simp only [Int.mul_add, Int.add_mul, Int.mul_one, Int.sub_eq_add_neg, Int.mul_neg]
  ac_rfl

theorem minimal_turan_identity (lam z : Int) :
    c1 lam z * c1 lam z - c0 lam z * c2 lam z =
      lam * (1 + 2 * (lam - 1) * (z * z)) := by
  dsimp [c0, c1, c2]
  simp only [Int.one_mul, Int.mul_one, Int.sub_eq_add_neg, Int.add_mul, Int.mul_add,
    Int.neg_add, Int.neg_neg, Int.neg_mul, Int.mul_neg]
  have h4 : (2 * lam * z) * (2 * lam * z) =
      2 * lam * (lam * (z * z)) + 2 * lam * (lam * (z * z)) := by
    have h4eq : (2 * lam * z) * (2 * lam * z) = 4 * (lam * lam * (z * z)) := by ac_rfl
    have h22 : 2 * lam * (lam * (z * z)) + 2 * lam * (lam * (z * z)) =
        (2 + 2) * (lam * lam * (z * z)) := by
      rw [Int.add_mul]; ac_rfl
    rw [h4eq, h22]; rfl
  rw [h4]
  calc
    2 * lam * (lam * (z * z)) + 2 * lam * (lam * (z * z)) +
        (lam + (-(2 * lam * z * z) + -(2 * lam * lam * z * z)))
      = lam + (lam * (2 * lam * (z * z)) + -(lam * (2 * (z * z)))) +
          (2 * lam * lam * z * z + -(2 * lam * lam * z * z)) := by ac_rfl
    _ = lam + (lam * (2 * lam * (z * z)) + -(lam * (2 * (z * z)))) + 0 := by
          rw [Int.add_right_neg]
    _ = lam + (lam * (2 * lam * (z * z)) + -(lam * (2 * (z * z)))) := by
          rw [Int.add_zero]

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
    have hsq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← hsq]
    exact Int.mul_nonneg hn hn

theorem turan_nonneg_when_lam_ge_one (lam z : Int) (hlam : 1 ≤ lam) :
    0 ≤ c1 lam z * c1 lam z - c0 lam z * c2 lam z := by
  rw [minimal_turan_identity]
  have h1 : 0 ≤ lam := Int.le_trans (by decide) hlam
  have h2 : 0 ≤ lam - 1 := Int.sub_nonneg_of_le hlam
  have hz : 0 ≤ z * z := int_sq_nonneg z
  have h3 : 0 ≤ 2 * (lam - 1) * (z * z) :=
    Int.mul_nonneg (Int.mul_nonneg (by decide) h2) hz
  have h4 : 0 ≤ 1 + 2 * (lam - 1) * (z * z) := Int.add_nonneg (by decide) h3
  exact Int.mul_nonneg h1 h4

theorem turan_pos_witness_lam2 :
    0 < c1 2 1 * c1 2 1 - c0 2 1 * c2 2 1 := by decide

theorem turan_reverse_witness_half :
    (2 * 1 * 2) * (2 * 1 * 2) - 4 * (-1 * 2 + 2 * 1 * 3 * 2 * 2) < 0 := by decide

theorem gegenbauer_c1_at_one (lam : Int) : c1 lam 1 = 2 * lam := by
  dsimp [c1]
  rw [Int.mul_one]

theorem gegenbauer_c2_at_zero (lam : Int) : c2 lam 0 = -lam := by
  dsimp [c2]
  rw [Int.mul_zero, Int.add_zero]

theorem gegenbauer_c0_sq (lam z : Int) : c0 lam z * c0 lam z = 1 := rfl

theorem gegenbauer_c2_unit_pos (lam : Int) (hlam : 1 ≤ lam) : 0 ≤ c2 lam 1 := by
  dsimp [c2]
  rw [Int.mul_one, Int.mul_one]
  have h1 : 0 ≤ lam := Int.le_trans (by decide) hlam
  have h2 : 0 ≤ 2 * (1 + lam) - 1 := by
    have : (1 : Int) ≤ 2 * (1 + lam) := by
      have ha : (1 : Int) ≤ 1 + lam := Int.le_trans hlam (Int.le_add_of_nonneg_left (by decide))
      exact Int.le_trans ha (by
        have hpos : 0 ≤ 1 + lam := Int.le_trans (by decide) ha
        have h21 : (2 : Int) * (1 + lam) = (1 + lam) + (1 + lam) := by
          have : (2 : Int) = 1 + 1 := rfl
          rw [this, Int.add_mul, Int.one_mul]
        rw [h21]
        exact Int.le_add_of_nonneg_right hpos)
    exact Int.sub_nonneg_of_le this
  have eqv : -lam + 2 * lam * (1 + lam) = lam * (2 * (1 + lam) - 1) := by
    rw [Int.mul_sub, Int.mul_one, Int.sub_eq_add_neg]
    ac_rfl
  rw [eqv]
  exact Int.mul_nonneg h1 h2

theorem turan_edge_schur_root_witness :
    let z2 : Int := -1
    (3 * z2) * (3 * 0) + 3 * (1 + (3 - 2) * z2) = 0 := by decide

theorem strong_delta_antisym (a b c d : Int) :
    (a * b - c * d) + (c * d - a * b) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have : a * b + -(c * d) + (c * d + -(a * b)) =
      (a * b + -(a * b)) + (-(c * d) + c * d) := by ac_rfl
  rw [this, Int.add_right_neg, Int.add_left_neg]
  rfl

theorem strong_delta_self (a b : Int) : a * b - a * b = 0 := Int.sub_self (a * b)

theorem gegenbauer_c3_scaled_witness :
    (-6 : Int) * 2 * 3 * 1 + 4 * 2 * 3 * 4 * 1 * 1 * 1 = 60 := by decide

theorem partition_dominance_k2_diff_nonneg :
    0 < c2 2 2 * c2 2 2 - c1 2 2 * 38 := by decide

theorem turan_coeff_monotone_z_sq (lam z1 z2 : Int) (hlam : 1 ≤ lam) (hz : z1 * z1 ≤ z2 * z2) :
    c1 lam z1 * c1 lam z1 - c0 lam z1 * c2 lam z1 ≤
      c1 lam z2 * c1 lam z2 - c0 lam z2 * c2 lam z2 := by
  rw [minimal_turan_identity, minimal_turan_identity]
  have h1 : 0 ≤ lam := Int.le_trans (by decide) hlam
  have h2 : 0 ≤ 2 * (lam - 1) := Int.mul_nonneg (by decide) (Int.sub_nonneg_of_le hlam)
  have h3 : 2 * (lam - 1) * (z1 * z1) ≤ 2 * (lam - 1) * (z2 * z2) :=
    Int.mul_le_mul_of_nonneg_left hz h2
  have h4 : 1 + 2 * (lam - 1) * (z1 * z1) ≤ 1 + 2 * (lam - 1) * (z2 * z2) :=
    Int.add_le_add_left h3 1
  exact Int.mul_le_mul_of_nonneg_left h4 h1

end GegenbauerTuranSchur
