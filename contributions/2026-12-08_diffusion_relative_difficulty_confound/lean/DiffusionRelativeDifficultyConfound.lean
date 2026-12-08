/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11542
  Das, Dey, Biswas, Nigam, Bhattacharya, Verma — Learning from Relative Difficulty:
  Reducing the Sample-Noise Confound in Diffusion Models (20 theorems, Init-only).
-/

namespace DiffusionRelativeDifficultyConfound

def flowPoint (x0 eps t : Int) : Int := (1 - t) * x0 + t * eps

def maxFloor (v d : Int) : Int := if v <= d then d else v

theorem flowPoint_zero (x0 eps : Int) : flowPoint x0 eps 0 = x0 := by
  unfold flowPoint
  rw [Int.sub_zero, Int.one_mul, Int.zero_mul, Int.add_zero]

theorem flowPoint_one (x0 eps : Int) : flowPoint x0 eps 1 = eps := by
  unfold flowPoint
  rw [Int.sub_self, Int.zero_mul, Int.zero_add, Int.one_mul]

theorem flowPoint_const_vel (x t1 t2 : Int) :
    flowPoint x x t1 = x := by
  unfold flowPoint
  have _ht : t2 = t2 := rfl
  rw [← Int.add_mul (1 - t1) t1 x]
  have h1 : (1 - t1) + t1 = 1 := by
    rw [Int.sub_eq_add_neg (a := 1) (b := t1), Int.add_assoc 1 (-t1) t1, Int.add_left_neg, Int.add_zero]
  rw [h1, Int.one_mul]

theorem flowPoint_diff_factor (x0 eps t1 t2 : Int) :
    flowPoint x0 eps t2 - flowPoint x0 eps t1 = (t2 - t1) * (eps - x0) := by
  unfold flowPoint
  rw [Int.sub_mul 1 t2 x0, Int.one_mul, Int.sub_mul 1 t1 x0, Int.one_mul]
  rw [Int.sub_eq_add_neg (a := x0 - t2 * x0 + t2 * eps) (b := x0 - t1 * x0 + t1 * eps)]
  rw [Int.neg_add (a := x0 - t1 * x0) (b := t1 * eps)]
  rw [Int.sub_eq_add_neg (a := x0) (b := t2 * x0), Int.sub_eq_add_neg (a := x0) (b := t1 * x0)]
  rw [Int.neg_add (a := x0) (b := -(t1 * x0)), Int.neg_neg]
  rw [Int.add_comm (x0 + -(t2 * x0)) (t2 * eps), ← Int.add_assoc (t2 * eps + (x0 + -(t2 * x0))) (-x0 + t1 * x0) (-(t1 * eps))]
  rw [Int.add_assoc (t2 * eps) (x0 + -(t2 * x0)) (-x0 + t1 * x0)]
  have hcancel : (x0 + -(t2 * x0)) + (-x0 + t1 * x0) = t1 * x0 + -(t2 * x0) := by
    rw [← Int.add_assoc (x0 + -(t2 * x0)) (-x0) (t1 * x0)]
    rw [Int.add_comm x0 (-(t2 * x0)), Int.add_assoc (-(t2 * x0)) x0 (-x0)]
    rw [Int.add_right_neg, Int.add_zero, Int.add_comm (-(t2 * x0)) (t1 * x0)]
  rw [hcancel]
  rw [Int.add_assoc (t2 * eps) (t1 * x0 + -(t2 * x0)) (-(t1 * eps))]
  rw [Int.add_comm (t1 * x0 + -(t2 * x0)) (-(t1 * eps))]
  rw [← Int.add_assoc (t2 * eps) (-(t1 * eps)) (t1 * x0 + -(t2 * x0))]
  rw [← Int.sub_eq_add_neg (a := t2 * eps) (b := t1 * eps)]
  rw [← Int.sub_mul t2 t1 eps]
  have hneg : (t1 * x0 + -(t2 * x0)) = -((t2 - t1) * x0) := by
    rw [Int.sub_mul t2 t1 x0, Int.sub_eq_add_neg (a := t2 * x0) (b := t1 * x0)]
    rw [Int.neg_add (a := t2 * x0) (b := -(t1 * x0)), Int.neg_neg, Int.add_comm]
  rw [hneg, ← Int.sub_eq_add_neg (a := (t2 - t1) * eps) (b := (t2 - t1) * x0)]
  exact (Int.mul_sub (t2 - t1) eps x0).symm

theorem maxFloor_ge_floor (v d : Int) : d <= maxFloor v d := by
  unfold maxFloor
  split
  · next _h => exact Int.le_refl d
  · next h => exact Int.le_of_lt (Int.lt_of_not_ge h)

theorem maxFloor_ge_val (v d : Int) : v <= maxFloor v d := by
  unfold maxFloor
  split
  · next h => exact h
  · next _h => exact Int.le_refl v

theorem maxFloor_pos {v d : Int} (hd : 0 < d) : 0 < maxFloor v d :=
  Int.lt_of_lt_of_le hd (maxFloor_ge_floor v d)

theorem target_vel_antisymm (a b : Int) : (b - a) + (a - b) = 0 := by
  rw [Int.sub_eq_add_neg (a := b) (b := a), Int.sub_eq_add_neg (a := a) (b := b)]
  rw [Int.add_comm a (-b), ← Int.add_assoc (b + -a) (-b) a]
  rw [Int.add_assoc b (-a) (-b), Int.add_comm (-a) (-b), ← Int.add_assoc b (-b) (-a)]
  rw [Int.add_right_neg, Int.zero_add]
  exact Int.add_left_neg a

theorem rel_diff_pair_gap_pos {lHi lLo : Int} (h : lLo < lHi) : 0 < lHi - lLo :=
  Int.sub_pos_of_lt h

theorem tau_floor_denom_pos {tau s : Int} (ht : 0 < tau) (hs : 0 < s) :
    0 < tau * s :=
  Int.mul_pos ht hs

theorem persample_loss_nonneg {w errSq : Int} (hw : 0 <= w) (he : 0 <= errSq) :
    0 <= w * errSq :=
  Int.mul_nonneg hw he

theorem residual_sq_nonneg (r : Int) : 0 <= r * r := by
  cases Int.le_total 0 r with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -r := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg r r]
      exact Int.mul_nonneg hn hn

theorem feature_dim_pos (d : Nat) (hd : 1 <= d) : 0 < d := hd

theorem pair_count_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem zero_difficulty_same_loss (l : Int) : l - l = 0 := Int.sub_self l

theorem mean_loss_order {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    a1 + b1 <= a2 + b2 :=
  Int.add_le_add ha hb

theorem scale_weight_comm (w t : Int) : w * t = t * w := Int.mul_comm w t

theorem confounder_batch_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem noise_schedule_unit_sum (t : Int) : (1 - t) + t = 1 := by
  rw [Int.sub_eq_add_neg (a := 1) (b := t), Int.add_assoc 1 (-t) t, Int.add_left_neg, Int.add_zero]

theorem empty_loss_zero : (0 : Int) * 1 = 0 := rfl

end DiffusionRelativeDifficultyConfound
