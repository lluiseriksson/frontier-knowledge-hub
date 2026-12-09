/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11090
  Vohl et al. — Wideband Pulsar Dispersion Delay Numerator & Telescoping Laws
  (20 theorems, Init-only).
-/

namespace PulsarDispersionDelayLaw

def dispNum (nu ref : Int) : Int := ref * ref - nu * nu

def dispAdd (nu mid ref : Int) : Int :=
  dispNum nu mid * (ref * ref) + dispNum mid ref * (nu * nu)

theorem disp_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem dispNum_factored (nu ref : Int) : dispNum nu ref = (ref - nu) * (ref + nu) := by
  unfold dispNum
  rw [Int.sub_mul ref nu (ref + nu), Int.mul_add ref ref nu, Int.mul_add nu ref nu, Int.mul_comm nu ref]
  rw [@Int.sub_eq_add_neg (ref * ref + ref * nu) (ref * nu + nu * nu), @Int.neg_add (ref * nu) (nu * nu)]
  rw [Int.add_assoc (ref * ref) (ref * nu) (-(ref * nu) + -(nu * nu)), <- Int.add_assoc (ref * nu) (-(ref * nu)) (-(nu * nu))]
  rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg (ref * ref) (nu * nu)]

theorem dispNum_self (nu : Int) : dispNum nu nu = 0 := by
  unfold dispNum
  exact Int.sub_self (nu * nu)

theorem dispNum_antisymm (nu ref : Int) : dispNum ref nu = -(dispNum nu ref) := by
  unfold dispNum
  rw [@Int.neg_sub (ref * ref) (nu * nu)]

theorem dispNum_sum_zero (nu ref : Int) : dispNum nu ref + dispNum ref nu = 0 := by
  rw [dispNum_antisymm]
  exact Int.add_left_neg (dispNum ref nu)

theorem dispNum_zero_nu (ref : Int) : dispNum 0 ref = ref * ref := by
  unfold dispNum
  rw [Int.mul_zero, Int.sub_zero]

theorem dispNum_pos {nu ref : Int} (h0 : 0 <= nu) (hlt : nu < ref) : 0 < dispNum nu ref := by
  rw [dispNum_factored]
  have h1 : 0 < ref - nu := Int.sub_pos_of_lt hlt
  have h2 : 0 < ref + nu := Int.add_pos_of_pos_of_nonneg (Int.lt_of_le_of_lt h0 hlt) h0
  exact Int.mul_pos h1 h2

theorem dispNum_nonneg {nu ref : Int} (h0 : 0 <= nu) (hle : nu <= ref) : 0 <= dispNum nu ref := by
  rw [dispNum_factored]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hle) (Int.add_nonneg (Int.le_trans h0 hle) h0)

theorem dispNum_even (nu ref : Int) : dispNum (-nu) (-ref) = dispNum nu ref := by
  unfold dispNum
  rw [Int.neg_mul_neg ref ref, Int.neg_mul_neg nu nu]

theorem dispNum_scale (c nu ref : Int) : dispNum (c * nu) (c * ref) = c * c * dispNum nu ref := by
  unfold dispNum
  have hk : forall z : Int, (c * z) * (c * z) = c * c * (z * z) := by
    intro z
    rw [Int.mul_assoc c z (c * z), Int.mul_comm z (c * z), Int.mul_assoc c z z, <- Int.mul_assoc c c (z * z)]
  rw [hk ref, hk nu, <- Int.mul_sub (c * c) (ref * ref) (nu * nu)]

theorem dispNum_double (nu : Int) : dispNum nu (2 * nu) = 3 * (nu * nu) := by
  unfold dispNum
  have h4 : (2 * nu) * (2 * nu) = 4 * (nu * nu) := by
    rw [Int.mul_assoc 2 nu (2 * nu), Int.mul_comm nu (2 * nu), Int.mul_assoc 2 nu nu, <- Int.mul_assoc 2 2 (nu * nu)]
    rfl
  rw [h4]
  have ht : (4 : Int) = 3 + 1 := rfl
  rw [ht, Int.add_mul 3 1 (nu * nu), Int.one_mul, Int.add_sub_cancel]

theorem dispNum_triple (nu : Int) : dispNum nu (3 * nu) = 8 * (nu * nu) := by
  unfold dispNum
  have h9 : (3 * nu) * (3 * nu) = 9 * (nu * nu) := by
    rw [Int.mul_assoc 3 nu (3 * nu), Int.mul_comm nu (3 * nu), Int.mul_assoc 3 nu nu, <- Int.mul_assoc 3 3 (nu * nu)]
    rfl
  rw [h9]
  have ht : (9 : Int) = 8 + 1 := rfl
  rw [ht, Int.add_mul 8 1 (nu * nu), Int.one_mul, Int.add_sub_cancel]

theorem dispAdd_telescope (nu mid ref : Int) :
    dispAdd nu mid ref = dispNum nu ref * (mid * mid) := by
  unfold dispAdd dispNum
  rw [Int.sub_mul (mid * mid) (nu * nu) (ref * ref), Int.sub_mul (ref * ref) (mid * mid) (nu * nu)]
  rw [Int.sub_mul (ref * ref) (nu * nu) (mid * mid)]
  rw [Int.mul_comm (ref * ref) (mid * mid), Int.mul_comm (nu * nu) (mid * mid)]
  rw [Int.mul_comm (nu * nu) (ref * ref)]
  rw [@Int.sub_eq_add_neg (mid * mid * (ref * ref)) (ref * ref * (nu * nu))]
  rw [@Int.sub_eq_add_neg (ref * ref * (nu * nu)) (mid * mid * (nu * nu))]
  rw [Int.add_assoc (mid * mid * (ref * ref)) (-(ref * ref * (nu * nu))) (ref * ref * (nu * nu) + -(mid * mid * (nu * nu)))]
  rw [<- Int.add_assoc (-(ref * ref * (nu * nu))) (ref * ref * (nu * nu)) (-(mid * mid * (nu * nu)))]
  rw [Int.add_left_neg, Int.zero_add, <- @Int.sub_eq_add_neg (mid * mid * (ref * ref)) (mid * mid * (nu * nu))]

theorem dispAdd_pos {nu mid ref : Int} (h0 : 0 <= nu) (h1 : nu < mid) (h2 : mid < ref) :
    0 < dispAdd nu mid ref := by
  rw [dispAdd_telescope]
  have hm : 0 < mid * mid := Int.mul_pos (Int.lt_of_le_of_lt h0 h1) (Int.lt_of_le_of_lt h0 h1)
  exact Int.mul_pos (dispNum_pos h0 (Int.lt_trans h1 h2)) hm

theorem dispNum_mono_ref {nu r1 r2 : Int} (h1 : 0 <= r1) (hr : r1 <= r2) :
    dispNum nu r1 <= dispNum nu r2 := by
  unfold dispNum
  have h2 : 0 <= r2 := Int.le_trans h1 hr
  exact Int.sub_le_sub_right (Int.mul_le_mul hr hr h1 h2) (nu * nu)

theorem dispNum_anti_nu {n1 n2 ref : Int} (h1 : 0 <= n1) (hn : n1 <= n2) :
    dispNum n2 ref <= dispNum n1 ref := by
  unfold dispNum
  have h2 : 0 <= n2 := Int.le_trans h1 hn
  exact Int.sub_le_sub_left (Int.mul_le_mul hn hn h1 h2) (ref * ref)

theorem dispNum_add_chain (nu mid ref : Int) :
    dispNum nu mid + dispNum mid ref = dispNum nu ref := by
  unfold dispNum
  rw [@Int.sub_eq_add_neg (mid * mid) (nu * nu), @Int.sub_eq_add_neg (ref * ref) (mid * mid)]
  rw [Int.add_comm (mid * mid) (-(nu * nu))]
  rw [Int.add_assoc (-(nu * nu)) (mid * mid) (ref * ref + -(mid * mid))]
  rw [Int.add_comm (ref * ref) (-(mid * mid)), <- Int.add_assoc (mid * mid) (-(mid * mid)) (ref * ref)]
  rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-(nu * nu)) (ref * ref)]
  rw [<- @Int.sub_eq_add_neg (ref * ref) (nu * nu)]

theorem dispNum_le_ref_sq {nu ref : Int} : dispNum nu ref <= ref * ref := by
  unfold dispNum
  have h1 := Int.sub_le_sub_left (disp_sq_nonneg nu) (ref * ref)
  rw [Int.sub_zero] at h1
  exact h1

theorem dispNum_ge_neg_nu_sq {nu ref : Int} : -(nu * nu) <= dispNum nu ref := by
  unfold dispNum
  have h1 := Int.sub_le_sub_right (disp_sq_nonneg ref) (nu * nu)
  rw [Int.zero_sub] at h1
  exact h1

theorem dispNum_diff_sq_gap (nu ref : Int) :
    dispNum nu ref - (ref - nu) * (ref - nu) = 2 * (nu * (ref - nu)) := by
  rw [dispNum_factored, Int.mul_comm (ref - nu) (ref + nu), <- Int.sub_mul (ref + nu) (ref - nu) (ref - nu)]
  have hg : (ref + nu) - (ref - nu) = 2 * nu := by
    rw [@Int.sub_eq_add_neg (ref + nu) (ref - nu), @Int.sub_eq_add_neg ref nu, @Int.neg_add ref (-nu), Int.neg_neg]
    rw [Int.add_comm ref nu, Int.add_assoc nu ref (-ref + nu), <- Int.add_assoc ref (-ref) nu]
    rw [Int.add_right_neg, Int.zero_add, <- Int.two_mul nu]
  rw [hg, Int.mul_assoc 2 nu (ref - nu)]

end PulsarDispersionDelayLaw
