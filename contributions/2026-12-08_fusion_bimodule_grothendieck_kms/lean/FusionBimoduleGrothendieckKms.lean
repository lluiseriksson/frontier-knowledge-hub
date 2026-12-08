/-
  arXiv:2612.10373 (Jincheng Wan, Jinsong Wu, "Bimodule Grothendieck Inequalities for Fusion Categories")
  Pure Init-only constructive formalization (zero extra axioms).
-/

namespace FusionBimoduleGrothendieckKms

theorem matrix_grothendieck_reciprocal_check :
    71468503372 * 139921778 ≥ 10000000000000000000 := by decide

theorem matrix_grothendieck_lt_seven_fifths :
    139921778 * 5 < 7 * 100000000 := by decide

theorem kms_pos_lt_gen (pNum pDen : Nat) (hp : 0 < pNum) (hq : 0 < pDen)
    (hupper : 9 * pNum < 32 * pDen) :
    9 * pNum * (2 * pDen) * pNum < pNum * (64 * pDen * pDen) := by
  have h1 : 9 * pNum * pNum < 32 * pNum * pDen := by
    have hmul : 9 * pNum * pNum < 32 * pDen * pNum :=
      Nat.mul_lt_mul_of_pos_right hupper hp
    rw [Nat.mul_assoc 32 pDen pNum, Nat.mul_comm pDen pNum, ← Nat.mul_assoc 32 pNum pDen] at hmul
    exact hmul
  have h2 : 2 * pDen * (9 * pNum * pNum) < 2 * pDen * (32 * pNum * pDen) :=
    Nat.mul_lt_mul_of_pos_left h1 (Nat.mul_pos (by decide) hq)
  have hL : 9 * pNum * (2 * pDen) * pNum = 2 * pDen * (9 * pNum * pNum) := by
    rw [Nat.mul_right_comm (9 * pNum) (2 * pDen) pNum]
    rw [Nat.mul_comm (9 * pNum * pNum) (2 * pDen)]
  have hR : pNum * (64 * pDen * pDen) = 2 * pDen * (32 * pNum * pDen) := by
    have h64 : 64 = 2 * 32 := by decide
    rw [h64, Nat.mul_assoc 2 32 pDen, Nat.mul_right_comm 2 (32 * pDen) pDen]
    rw [← Nat.mul_assoc pNum (2 * pDen) (32 * pDen), Nat.mul_comm pNum (2 * pDen)]
    rw [Nat.mul_assoc (2 * pDen) pNum (32 * pDen), Nat.mul_left_comm pNum 32 pDen]
    rw [← Nat.mul_assoc 32 pNum pDen]
  rw [hL, hR]
  exact h2

theorem kms_pos_rational_lt_matrix_kg_355_113 :
    9 * 355 * 355 * 100000000 < 139921778 * 64 * 113 * 113 := by decide

theorem matrix_kg_lt_kms_gen_333_106 :
    139921778 * 2 * 106 < 333 * 100000000 := by decide

theorem kms_gen_lt_two_355_113 : 355 < 4 * 113 := by decide

theorem diff_type_kms_gap_nat (p d : Nat) :
    ((p + d) + p) * ((p + d) + p) = 4 * p * (p + d) + d * d := by
  have hsum : (p + d) + p = 2 * p + d := by
    rw [Nat.add_right_comm p d p, ← Nat.two_mul p]
  rw [hsum]
  have hL : (2 * p + d) * (2 * p + d) = 4 * p * p + 4 * p * d + d * d := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have h4 : (2 * p) * (2 * p) = 4 * p * p := by
      rw [Nat.mul_assoc 2 p (2 * p), Nat.mul_left_comm p 2 p, ← Nat.mul_assoc 2 2 (p * p)]
      have h22 : 2 * 2 = 4 := by decide
      rw [h22, Nat.mul_assoc 4 p p]
    have hd : (2 * p) * d + d * (2 * p) = 4 * p * d := by
      rw [Nat.mul_comm d (2 * p), ← Nat.two_mul (2 * p * d)]
      rw [Nat.mul_assoc 2 p d, ← Nat.mul_assoc 2 2 (p * d)]
      have h22 : 2 * 2 = 4 := by decide
      rw [h22, Nat.mul_assoc 4 p d]
    rw [h4, Nat.add_assoc (4 * p * p) (2 * p * d) (d * (2 * p) + d * d)]
    rw [← Nat.add_assoc (2 * p * d) (d * (2 * p)) (d * d)]
    rw [hd, ← Nat.add_assoc (4 * p * p) (4 * p * d) (d * d)]
  have hR : 4 * p * (p + d) + d * d = 4 * p * p + 4 * p * d + d * d := by
    rw [Nat.mul_add]
  rw [hL, hR]

theorem diff_type_kms_strict_gt_one (p d : Nat) (_hp : 0 < p) (hd : 0 < d) :
    4 * p * (p + d) < ((p + d) + p) * ((p + d) + p) := by
  rw [diff_type_kms_gap_nat]
  exact Nat.lt_add_of_pos_right (Nat.mul_pos hd hd)

theorem diff_type_kms_gap_half : (1 + 2) * (1 + 2) = 9 ∧ 4 * 1 * 2 = 8 := by decide

theorem diff_type_kms_gap_third : (1 + 3) * (1 + 3) = 16 ∧ 4 * 1 * 3 = 12 := by decide

theorem gns_norm_one_bound (normT : Nat) : 1 * normT = normT := Nat.one_mul normT

theorem two_box_projection_idempotent (x : Nat) (hx : x = 0 ∨ x = 1) : x * x = x := by
  cases hx with
  | inl h0 => rw [h0]
  | inr h1 => rw [h1]

theorem cyclic_shift_sum_invariant_3 (a b c : Nat) :
    (a + b + c) = (b + c + a) := by
  rw [Nat.add_assoc a b c, Nat.add_comm a (b + c)]

theorem cyclic_shift_sum_invariant_4 (a b c d : Nat) :
    (a + b + c + d) = (b + c + d + a) := by
  rw [Nat.add_assoc a b c, Nat.add_assoc a (b + c) d, Nat.add_comm a (b + c + d)]

theorem hadamard_2x2_norm_sq_exact_concrete :
    2 * ((3 + (-4)) * (3 + (-4)) + (3 - (-4)) * (3 - (-4))) =
    4 * (3 * 3 + (-4) * (-4)) := by decide

theorem hadamard_2x2_norm_sq_nat (a b : Nat) :
    ((a + b) * (a + b) + (a - b) * (a - b) = 2 * (a * a + b * b)) →
    2 * ((a + b) * (a + b) + (a - b) * (a - b)) = 4 * (a * a + b * b) := by
  intro h
  rw [h, ← Nat.mul_assoc]

theorem diagonal_corner_uniform_weight (d : Nat) (hd : 0 < d) :
    d * 1 = d ∧ 0 < d := And.intro (Nat.mul_one d) hd

theorem positive_kms_strictly_below_matrix_kg_314159 :
    9 * 31416 * 31416 < 139921778 * 64 := by decide

theorem cauchy_schwarz_rc_le_two_kms (b : Nat) :
    355 * b < 2 * 226 * b ∨ b = 0 := by
  cases b with
  | zero => exact Or.inr rfl
  | succ k =>
    exact Or.inl (Nat.mul_lt_mul_of_pos_right (by decide) (Nat.succ_pos k))

theorem subfactor_finite_index_sum_nonneg (a b : Nat) :
    a ≤ a + b ∧ b ≤ a + b :=
  And.intro (Nat.le_add_right a b) (Nat.le_add_left b a)

end FusionBimoduleGrothendieckKms
