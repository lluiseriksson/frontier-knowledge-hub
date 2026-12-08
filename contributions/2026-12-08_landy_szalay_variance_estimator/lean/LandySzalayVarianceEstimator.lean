/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11253
  Li, Sun, Xiao, Feng, Xu, Li, Zhu, Chen & Yu — Landy-Szalay Estimator Identity
  (20 theorems, Init-only).
-/

namespace LandySzalayVarianceEstimator

def lsNum (dd dr rr : Int) : Int := dd - 2 * dr + rr

def sepDiffSq (d r : Int) : Int := (d - r) * (d - r)

theorem ls_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem lsNum_unclustered (u : Int) : lsNum u u u = 0 := by
  unfold lsNum
  rw [Int.two_mul u, @Int.sub_eq_add_neg u (u + u), @Int.neg_add u u]
  rw [<- Int.add_assoc u (-u) (-u), Int.add_right_neg, Int.zero_add, Int.add_left_neg]

theorem lsNum_separable_eq_sq (d r : Int) :
    lsNum (d * d) (d * r) (r * r) = sepDiffSq d r := by
  unfold lsNum sepDiffSq
  rw [@Int.sub_eq_add_neg d r, Int.add_mul d (-r) (d + -r)]
  rw [Int.mul_add d d (-r), Int.mul_add (-r) d (-r)]
  rw [Int.mul_neg d r, Int.neg_mul r d, Int.neg_mul_neg r r, Int.mul_comm r d]
  rw [Int.two_mul (d * r), @Int.sub_eq_add_neg (d * d) (d * r + d * r), @Int.neg_add (d * r) (d * r)]
  rw [Int.add_assoc (d * d) (-(d * r) + -(d * r)) (r * r), Int.add_assoc (-(d * r)) (-(d * r)) (r * r), <- Int.add_assoc (d * d) (-(d * r)) (-(d * r) + r * r)]

theorem lsNum_separable_nonneg (d r : Int) : 0 <= lsNum (d * d) (d * r) (r * r) := by
  rw [lsNum_separable_eq_sq]
  exact ls_sq_nonneg (d - r)

theorem lsNum_separable_symm (d r : Int) :
    lsNum (d * d) (d * r) (r * r) = lsNum (r * r) (r * d) (d * d) := by
  rw [lsNum_separable_eq_sq d r, lsNum_separable_eq_sq r d]
  unfold sepDiffSq
  rw [<- Int.neg_sub d r, Int.neg_mul_neg]

theorem lsNum_symm_outer (dd dr rr : Int) : lsNum dd dr rr = lsNum rr dr dd := by
  unfold lsNum
  rw [@Int.sub_eq_add_neg dd (2 * dr), @Int.sub_eq_add_neg rr (2 * dr)]
  rw [Int.add_assoc dd (-(2 * dr)) rr, Int.add_comm (-(2 * dr)) rr]
  rw [<- Int.add_assoc dd rr (-(2 * dr)), Int.add_comm dd rr]
  rw [Int.add_assoc rr dd (-(2 * dr)), Int.add_comm dd (-(2 * dr)), <- Int.add_assoc rr (-(2 * dr)) dd]

theorem lsNum_shift_common (dd dr rr c : Int) :
    lsNum (dd + 2 * c) (dr + c) rr = lsNum dd dr rr := by
  unfold lsNum
  rw [Int.mul_add 2 dr c, @Int.sub_eq_add_neg (dd + 2 * c) (2 * dr + 2 * c), @Int.neg_add (2 * dr) (2 * c)]
  rw [Int.add_assoc dd (2 * c) (-(2 * dr) + -(2 * c)), Int.add_comm (-(2 * dr)) (-(2 * c))]
  rw [<- Int.add_assoc (2 * c) (-(2 * c)) (-(2 * dr)), Int.add_right_neg, Int.zero_add]
  rw [@Int.sub_eq_add_neg dd (2 * dr)]

theorem lsNum_shift_right (dd dr rr c : Int) :
    lsNum dd (dr + c) (rr + 2 * c) = lsNum dd dr rr := by
  rw [lsNum_symm_outer dd (dr + c) (rr + 2 * c), lsNum_shift_common rr dr dd c]
  exact lsNum_symm_outer rr dr dd

theorem lsNum_poisson_excess (rr delta excess : Int) :
    lsNum (rr + 2 * delta + excess) (rr + delta) rr = excess := by
  unfold lsNum
  rw [Int.mul_add 2 rr delta, @Int.sub_eq_add_neg (rr + 2 * delta + excess) (2 * rr + 2 * delta)]
  rw [@Int.neg_add (2 * rr) (2 * delta)]
  rw [Int.two_mul rr, @Int.neg_add rr rr]
  rw [Int.add_assoc (rr + 2 * delta) excess (-(rr) + -(rr) + -(2 * delta))]
  rw [Int.add_comm excess (-(rr) + -(rr) + -(2 * delta))]
  rw [<- Int.add_assoc (rr + 2 * delta) (-(rr) + -(rr) + -(2 * delta)) excess]
  rw [Int.add_assoc (rr + 2 * delta + (-(rr) + -(rr) + -(2 * delta))) excess rr]
  rw [Int.add_comm excess rr, <- Int.add_assoc (rr + 2 * delta + (-(rr) + -(rr) + -(2 * delta))) rr excess]
  rw [Int.add_assoc rr (2 * delta) (-(rr) + -(rr) + -(2 * delta))]
  rw [Int.add_comm (-(rr) + -(rr)) (-(2 * delta))]
  rw [<- Int.add_assoc (2 * delta) (-(2 * delta)) (-(rr) + -(rr)), Int.add_right_neg, Int.zero_add]
  rw [<- Int.add_assoc rr (-(rr)) (-(rr)), Int.add_right_neg, Int.zero_add, Int.add_left_neg, Int.zero_add]

theorem lsNum_zero_dr (dd rr : Int) : lsNum dd 0 rr = dd + rr := by
  unfold lsNum
  rw [Int.mul_zero, Int.sub_zero]

theorem lsNum_mono_dd {d1 d2 dr rr : Int} (h : d1 <= d2) :
    lsNum d1 dr rr <= lsNum d2 dr rr :=
  Int.add_le_add_right (Int.sub_le_sub_right h (2 * dr)) rr

theorem lsNum_mono_rr {dd dr r1 r2 : Int} (h : r1 <= r2) :
    lsNum dd dr r1 <= lsNum dd dr r2 :=
  Int.add_le_add_left h (dd - 2 * dr)

theorem lsNum_anti_dr {dd d1 d2 rr : Int} (h : d1 <= d2) :
    lsNum dd d2 rr <= lsNum dd d1 rr :=
  Int.add_le_add_right
    (Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt (by decide : (0 : Int) < 2))) dd)
    rr

theorem lsNum_add (d1 d2 r1 r2 c1 c2 : Int) :
    lsNum (d1 + d2) (r1 + r2) (c1 + c2) = lsNum d1 r1 c1 + lsNum d2 r2 c2 := by
  unfold lsNum
  rw [Int.mul_add 2 r1 r2]
  rw [@Int.sub_eq_add_neg (d1 + d2) (2 * r1 + 2 * r2), @Int.neg_add (2 * r1) (2 * r2)]
  rw [@Int.sub_eq_add_neg d1 (2 * r1), @Int.sub_eq_add_neg d2 (2 * r2)]
  -- Rearrange ((d1 + d2) + (-2r1 + -2r2)) + (c1 + c2)
  rw [Int.add_assoc d1 d2 (-(2 * r1) + -(2 * r2)), Int.add_comm d2 (-(2 * r1) + -(2 * r2))]
  rw [Int.add_assoc (-(2 * r1)) (-(2 * r2)) d2, <- Int.add_assoc d1 (-(2 * r1)) (-(2 * r2) + d2)]
  rw [Int.add_comm (-(2 * r2)) d2]
  rw [Int.add_assoc (d1 + -(2 * r1)) (d2 + -(2 * r2)) (c1 + c2)]
  rw [<- Int.add_assoc (d2 + -(2 * r2)) c1 c2, Int.add_comm (d2 + -(2 * r2)) c1]
  rw [Int.add_assoc c1 (d2 + -(2 * r2)) c2, <- Int.add_assoc (d1 + -(2 * r1)) c1 ((d2 + -(2 * r2)) + c2)]

theorem lsNum_linear_scale (k dd dr rr : Int) :
    lsNum (k * dd) (k * dr) (k * rr) = k * lsNum dd dr rr := by
  unfold lsNum
  rw [Int.mul_add k (dd - 2 * dr) rr, Int.mul_sub k dd (2 * dr)]
  rw [<- Int.mul_assoc k 2 dr, Int.mul_comm k 2, Int.mul_assoc 2 k dr]

theorem lsNum_empty_data (rr : Int) : lsNum 0 0 rr = rr := by
  rw [lsNum_zero_dr, Int.zero_add]

theorem sepDiffSq_shift (d r c : Int) : sepDiffSq (d + c) (r + c) = sepDiffSq d r := by
  unfold sepDiffSq
  rw [Int.add_sub_add_right]

theorem lsNum_sample_excess : lsNum 144 120 100 = 4 := rfl

theorem lsNum_sample_unclustered : lsNum 49 49 49 = 0 := rfl

theorem lsNum_sample_negative : lsNum 25 45 81 = 16 := rfl

end LandySzalayVarianceEstimator
