/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11130
  Oktay K. Pashaev — p-Adic NLS q-Difference Operator [A]_q = (A^q - A)/(q - 1) Polynomial Laws
  (20 theorems, Init-only).
-/

namespace PadicSchrodingerQCalculus

def qBox2 (phi : Int) : Int := phi * phi - phi

def qBox3 (phi : Int) : Int := phi * phi * phi - phi

def qNum3 (q : Int) : Int := 1 + q + q * q

theorem qBox2_factored (phi : Int) : qBox2 phi = phi * (phi - 1) := by
  unfold qBox2
  rw [Int.mul_sub phi phi 1, Int.mul_one]

theorem qBox2_zero : qBox2 0 = 0 := rfl

theorem qBox2_one : qBox2 1 = 0 := by
  rw [qBox2_factored, Int.sub_self, Int.mul_zero]

theorem qBox2_neg_one : qBox2 (-1) = 2 := by decide

theorem qBox2_nonneg_above {phi : Int} (h : 1 <= phi) : 0 <= qBox2 phi := by
  rw [qBox2_factored]
  exact Int.mul_nonneg (Int.le_trans (by decide : (0 : Int) <= 1) h) (Int.sub_nonneg_of_le h)

theorem qBox2_nonpos_unit {phi : Int} (h0 : 0 <= phi) (h1 : phi <= 1) : qBox2 phi <= 0 := by
  rw [qBox2_factored]
  have hn : 0 <= -(phi * (phi - 1)) := by
    rw [<- Int.mul_neg phi (phi - 1), @Int.neg_sub phi 1]
    exact Int.mul_nonneg h0 (Int.sub_nonneg_of_le h1)
  have hle := Int.neg_le_neg hn
  rw [Int.neg_zero, Int.neg_neg] at hle
  exact hle

theorem qBox3_factored (phi : Int) : qBox3 phi = phi * (phi - 1) * (phi + 1) := by
  unfold qBox3
  rw [Int.mul_sub phi phi 1, Int.mul_one]
  rw [Int.mul_add (phi * phi - phi) phi 1, Int.mul_one]
  rw [Int.sub_mul (phi * phi) phi phi]
  rw [@Int.sub_eq_add_neg (phi * phi * phi) (phi * phi), @Int.sub_eq_add_neg (phi * phi) phi]
  rw [Int.add_assoc (phi * phi * phi) (-(phi * phi)) (phi * phi + -phi)]
  rw [<- Int.add_assoc (-(phi * phi)) (phi * phi) (-phi), Int.add_left_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (phi * phi * phi) phi]

theorem qBox3_zero : qBox3 0 = 0 := rfl

theorem qBox3_one : qBox3 1 = 0 := by
  rw [qBox3_factored, Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem qBox3_neg_one : qBox3 (-1) = 0 := by
  rw [qBox3_factored, Int.add_left_neg, Int.mul_zero]

theorem qBox3_odd (phi : Int) : qBox3 (-phi) = -(qBox3 phi) := by
  unfold qBox3
  rw [Int.neg_mul_neg phi phi, Int.mul_neg (phi * phi) phi, @Int.sub_eq_add_neg (-(phi * phi * phi)) (-phi)]
  rw [<- @Int.neg_add (phi * phi * phi) (-phi), <- @Int.sub_eq_add_neg (phi * phi * phi) phi]

theorem qBox3_eq_qBox2_step (phi : Int) : qBox3 phi = qBox2 phi * (phi + 1) := by
  rw [qBox3_factored, qBox2_factored]

theorem qNum3_geo_sum (q : Int) : (q - 1) * qNum3 q = q * q * q - 1 := by
  unfold qNum3
  rw [Int.sub_mul q 1 (1 + q + q * q), Int.one_mul]
  rw [Int.mul_add q (1 + q) (q * q), Int.mul_add q 1 q, Int.mul_one q]
  rw [@Int.sub_eq_add_neg ((q + q * q) + q * (q * q)) (1 + q + q * q)]
  rw [<- Int.mul_assoc q q q]
  rw [Int.add_comm (q + q * q) (q * q * q)]
  rw [Int.add_assoc (q * q * q) (q + q * q) (-(1 + q + q * q))]
  rw [@Int.neg_add (1 + q) (q * q), @Int.neg_add 1 q]
  rw [Int.add_comm (-1) (-q), Int.add_comm (-q + -1) (-(q * q))]
  rw [Int.add_assoc q (q * q) (-(q * q) + (-q + -1)), <- Int.add_assoc (q * q) (-(q * q)) (-q + -1)]
  rw [Int.add_right_neg, Int.zero_add, <- Int.add_assoc q (-q) (-1), Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (q * q * q) 1]

theorem qNum3_pos {q : Int} (hq : 0 <= q) : 0 < qNum3 q := by
  unfold qNum3
  have h1 : 0 <= q + q * q := Int.add_nonneg hq (Int.mul_nonneg hq hq)
  rw [Int.add_assoc 1 q (q * q)]
  exact Int.add_pos_of_pos_of_nonneg (by decide : (0 : Int) < 1) h1

theorem qNum3_mono {q1 q2 : Int} (h0 : 0 <= q1) (hq : q1 <= q2) : qNum3 q1 <= qNum3 q2 := by
  unfold qNum3
  exact Int.add_le_add (Int.add_le_add_left hq 1) (Int.mul_le_mul hq hq h0 (Int.le_trans h0 hq))

theorem qNum3_step (q : Int) : qNum3 q = 1 + q * (1 + q) := by
  unfold qNum3
  rw [Int.mul_add q 1 q, Int.mul_one q, <- Int.add_assoc 1 q (q * q)]

theorem qBox2_sample : qBox2 3 = 6 := rfl

theorem qBox3_sample : qBox3 3 = 24 := rfl

theorem qNum3_sample : qNum3 2 = 7 := rfl

theorem qNum3_geo_sample : (2 - 1) * qNum3 2 = 7 := rfl

end PadicSchrodingerQCalculus
