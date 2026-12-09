/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11131
  Hassan Hassanabadi — Visible-Hidden Nonlinear Electrodynamics Coupled Invariant Positivity
  (20 theorems, Init-only).
-/

namespace VisibleHiddenNedInvariant

def coupledW (u v alpha : Int) : Int := u * u + v * v + alpha * (u * v)

def decoupledW (u v : Int) : Int := u * u + v * v

theorem ned_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem coupledW_complete_square (u v alpha : Int) :
    4 * coupledW u v alpha =
      (2 * u + alpha * v) * (2 * u + alpha * v) + (4 - alpha * alpha) * (v * v) := by
  unfold coupledW
  rw [Int.mul_add 4 (u * u + v * v) (alpha * (u * v)), Int.mul_add 4 (u * u) (v * v)]
  rw [Int.add_mul (2 * u) (alpha * v) (2 * u + alpha * v)]
  rw [Int.mul_add (2 * u) (2 * u) (alpha * v), Int.mul_add (alpha * v) (2 * u) (alpha * v)]
  rw [Int.sub_mul 4 (alpha * alpha) (v * v)]
  have h4 : (2 : Int) * 2 = 4 := rfl
  have h2u : 2 * u * (2 * u) = 4 * (u * u) := by
    rw [Int.mul_assoc 2 u (2 * u), Int.mul_comm u (2 * u), Int.mul_assoc 2 u u, <- Int.mul_assoc 2 2 (u * u), h4]
  have hav : alpha * v * (alpha * v) = alpha * alpha * (v * v) := by
    rw [Int.mul_assoc alpha v (alpha * v), Int.mul_comm v (alpha * v), Int.mul_assoc alpha v v, <- Int.mul_assoc alpha alpha (v * v)]
  have huv1 : 2 * u * (alpha * v) = 2 * (alpha * (u * v)) := by
    rw [Int.mul_assoc 2 u (alpha * v), Int.mul_comm u (alpha * v), Int.mul_assoc alpha v u, Int.mul_comm v u]
  have huv2 : alpha * v * (2 * u) = 2 * (alpha * (u * v)) := by
    rw [Int.mul_comm (alpha * v) (2 * u)]
    exact huv1
  have h24 : 2 * (alpha * (u * v)) + 2 * (alpha * (u * v)) = 4 * (alpha * (u * v)) := by
    have ht : (2 : Int) + 2 = 4 := rfl
    rw [<- Int.add_mul 2 2 (alpha * (u * v)), ht]
  rw [h2u, hav, huv1, huv2]
  have hL : (4 * (u * u) + 2 * (alpha * (u * v))) + (2 * (alpha * (u * v)) + alpha * alpha * (v * v)) +
      (4 * (v * v) - alpha * alpha * (v * v)) =
      (4 * (u * u) + 4 * (v * v)) + 4 * (alpha * (u * v)) := by
    rw [Int.add_assoc (4 * (u * u)) (2 * (alpha * (u * v))) (2 * (alpha * (u * v)) + alpha * alpha * (v * v))]
    rw [<- Int.add_assoc (2 * (alpha * (u * v))) (2 * (alpha * (u * v))) (alpha * alpha * (v * v)), h24]
    rw [Int.add_assoc (4 * (u * u)) (4 * (alpha * (u * v)) + alpha * alpha * (v * v)) (4 * (v * v) - alpha * alpha * (v * v))]
    rw [Int.add_comm (4 * (alpha * (u * v))) (alpha * alpha * (v * v))]
    rw [Int.add_assoc (alpha * alpha * (v * v)) (4 * (alpha * (u * v))) (4 * (v * v) - alpha * alpha * (v * v))]
    rw [Int.add_comm (4 * (alpha * (u * v))) (4 * (v * v) - alpha * alpha * (v * v))]
    rw [<- Int.add_assoc (alpha * alpha * (v * v)) (4 * (v * v) - alpha * alpha * (v * v)) (4 * (alpha * (u * v)))]
    rw [Int.add_comm (alpha * alpha * (v * v)) (4 * (v * v) - alpha * alpha * (v * v))]
    rw [Int.sub_add_cancel (4 * (v * v)) (alpha * alpha * (v * v))]
    rw [<- Int.add_assoc (4 * (u * u)) (4 * (v * v)) (4 * (alpha * (u * v)))]
  exact hL.symm

theorem coupledW_nonneg {u v alpha : Int} (ha : alpha * alpha <= 4) : 0 <= coupledW u v alpha := by
  have h4 : 0 <= 4 * coupledW u v alpha := by
    rw [coupledW_complete_square]
    exact Int.add_nonneg (ned_sq_nonneg (2 * u + alpha * v))
      (Int.mul_nonneg (Int.sub_nonneg_of_le ha) (ned_sq_nonneg v))
  match Int.decLe 0 (coupledW u v alpha) with
  | isTrue h => exact h
  | isFalse hnw =>
    have hw_neg : coupledW u v alpha + 1 <= 0 := Int.lt_of_not_ge hnw
    have h1 := Int.add_le_add_left hw_neg (-coupledW u v alpha)
    rw [<- Int.add_assoc (-coupledW u v alpha) (coupledW u v alpha) 1, Int.add_left_neg, Int.zero_add, Int.add_zero] at h1
    have hpos : 0 < -coupledW u v alpha := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h1
    have hm := Int.mul_pos (by decide : (0 : Int) < 4) hpos
    rw [Int.mul_neg 4 (coupledW u v alpha)] at hm
    have hlt := Int.neg_lt_neg hm
    rw [Int.neg_zero, Int.neg_neg] at hlt
    exact absurd (Int.lt_of_le_of_lt h4 hlt) (Int.lt_irrefl 0)

theorem coupledW_zero_alpha (u v : Int) : coupledW u v 0 = decoupledW u v := by
  unfold coupledW decoupledW
  rw [Int.zero_mul (u * v), Int.add_zero]

theorem coupledW_alpha_two (u v : Int) : coupledW u v 2 = (u + v) * (u + v) := by
  unfold coupledW
  rw [Int.add_mul u v (u + v), Int.mul_add u u v, Int.mul_add v u v, Int.mul_comm v u]
  rw [Int.two_mul (u * v), Int.add_assoc (u * u) (u * v) (u * v + v * v)]
  rw [Int.add_comm (u * v) (u * v + v * v), Int.add_assoc (u * v) (v * v) (u * v)]
  rw [Int.add_comm (v * v) (u * v), <- Int.add_assoc (u * v) (u * v) (v * v)]
  rw [Int.add_comm (u * v + u * v) (v * v), <- Int.add_assoc (u * u) (v * v) (u * v + u * v)]

theorem coupledW_alpha_neg_two (u v : Int) : coupledW u v (-2) = (u - v) * (u - v) := by
  unfold coupledW
  rw [Int.sub_mul u v (u - v), Int.mul_sub u u v, Int.mul_sub v u v, Int.mul_comm v u]
  rw [Int.neg_mul 2 (u * v), Int.two_mul (u * v)]
  rw [@Int.sub_eq_add_neg (u * u) (u * v), @Int.sub_eq_add_neg (u * v) (v * v)]
  rw [@Int.sub_eq_add_neg (u * u + -(u * v)) (u * v + -(v * v)), @Int.neg_add (u * v) (-(v * v)), Int.neg_neg]
  rw [Int.add_assoc (u * u) (-(u * v)) (-(u * v) + v * v), <- Int.add_assoc (-(u * v)) (-(u * v)) (v * v)]
  rw [Int.add_comm (-(u * v) + -(u * v)) (v * v), <- Int.add_assoc (u * u) (v * v) (-(u * v) + -(u * v))]
  rw [<- @Int.neg_add (u * v) (u * v)]

theorem coupledW_symm (u v alpha : Int) : coupledW v u alpha = coupledW u v alpha := by
  unfold coupledW
  rw [Int.add_comm (v * v) (u * u), Int.mul_comm v u]

theorem coupledW_even_both (u v alpha : Int) : coupledW (-u) (-v) alpha = coupledW u v alpha := by
  unfold coupledW
  rw [Int.neg_mul_neg u u, Int.neg_mul_neg v v, Int.neg_mul_neg u v]

theorem coupledW_flip_u (u v alpha : Int) : coupledW (-u) v alpha = coupledW u v (-alpha) := by
  unfold coupledW
  rw [Int.neg_mul_neg u u, Int.neg_mul u v, Int.mul_neg alpha (u * v), Int.neg_mul alpha (u * v)]

theorem coupledW_scale (k u v alpha : Int) :
    coupledW (k * u) (k * v) alpha = k * k * coupledW u v alpha := by
  unfold coupledW
  have hu : k * u * (k * u) = k * k * (u * u) := by
    rw [Int.mul_assoc k u (k * u), Int.mul_comm u (k * u), Int.mul_assoc k u u, <- Int.mul_assoc k k (u * u)]
  have hv : k * v * (k * v) = k * k * (v * v) := by
    rw [Int.mul_assoc k v (k * v), Int.mul_comm v (k * v), Int.mul_assoc k v v, <- Int.mul_assoc k k (v * v)]
  have huv : alpha * (k * u * (k * v)) = k * k * (alpha * (u * v)) := by
    have hk : k * u * (k * v) = k * k * (u * v) := by
      rw [Int.mul_assoc k u (k * v), <- Int.mul_assoc u k v, Int.mul_comm u k, Int.mul_assoc k u v, <- Int.mul_assoc k k (u * v)]
    rw [hk, <- Int.mul_assoc alpha (k * k) (u * v), Int.mul_comm alpha (k * k), Int.mul_assoc (k * k) alpha (u * v)]
  rw [hu, hv, huv, <- Int.mul_add (k * k) (u * u) (v * v), <- Int.mul_add (k * k) (u * u + v * v) (alpha * (u * v))]

theorem coupledW_only_vis (u alpha : Int) : coupledW u 0 alpha = u * u := by
  unfold coupledW
  rw [Int.mul_zero 0, Int.add_zero, Int.mul_zero u, Int.mul_zero alpha, Int.add_zero]

theorem coupledW_only_hid (v alpha : Int) : coupledW 0 v alpha = v * v := by
  unfold coupledW
  rw [Int.zero_mul 0, Int.zero_add, Int.zero_mul v, Int.mul_zero alpha, Int.add_zero]

theorem coupledW_mono_alpha {u v a1 a2 : Int} (huv : 0 <= u * v) (ha : a1 <= a2) :
    coupledW u v a1 <= coupledW u v a2 := by
  unfold coupledW
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right ha huv) (u * u + v * v)

theorem decoupledW_nonneg (u v : Int) : 0 <= decoupledW u v :=
  Int.add_nonneg (ned_sq_nonneg u) (ned_sq_nonneg v)

theorem decoupledW_symm (u v : Int) : decoupledW u v = decoupledW v u := by
  unfold decoupledW
  exact Int.add_comm (u * u) (v * v)

theorem decoupledW_diag (u : Int) : decoupledW u u = 2 * (u * u) := by
  unfold decoupledW
  exact (Int.two_mul (u * u)).symm

theorem coupledW_sample : coupledW 3 4 1 = 37 := rfl

theorem coupledW_zero_sample : coupledW 2 (-2) 2 = 0 := rfl

theorem coupledW_pure_vis_sample : coupledW 5 0 3 = 25 := rfl

theorem coupledW_square_sample : 4 * coupledW 3 4 1 = 148 := rfl

end VisibleHiddenNedInvariant
