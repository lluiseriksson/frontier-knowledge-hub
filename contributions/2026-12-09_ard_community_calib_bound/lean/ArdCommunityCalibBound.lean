/-
  arXiv:2612.10942 — ARD Community Detection Calibration & Proxy Perturbation Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ArdCommunityCalibBound

def ardMean (b s q : Int) : Int := b * s * q

def proxyDiff (nu b w : Int) : Int := nu - b * w

def proxySlackSq (nu b w d eps : Int) : Int := (d * eps) * (d * eps) - (nu - b * w) * (nu - b * w)

def cvDenom (uV : Int) : Int := 16 * (1 + uV)

def tailQuad (x d eps : Int) : Int := x * x + d * d * (eps * eps)

theorem ard_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem ardMean_zero_b (s q : Int) : ardMean 0 s q = 0 := by
  unfold ardMean
  rw [Int.zero_mul, Int.zero_mul]

theorem ardMean_zero_q (b s : Int) : ardMean b s 0 = 0 := by
  unfold ardMean
  rw [Int.mul_zero]

theorem ardMean_nonneg {b s q : Int} (hb : 0 <= b) (hs : 0 <= s) (hq : 0 <= q) :
    0 <= ardMean b s q :=
  Int.mul_nonneg (Int.mul_nonneg hb hs) hq

theorem ardMean_mono_q {b s q1 q2 : Int} (hb : 0 <= b) (hs : 0 <= s) (hq : q1 <= q2) :
    ardMean b s q1 <= ardMean b s q2 :=
  Int.mul_le_mul_of_nonneg_left hq (Int.mul_nonneg hb hs)

theorem ardMean_scale_b (k b s q : Int) : ardMean (k * b) s q = k * ardMean b s q := by
  unfold ardMean
  rw [Int.mul_assoc k b s, Int.mul_assoc k (b * s) q]

theorem ardMean_diff_factor (b s q1 q2 : Int) :
    ardMean b s q1 - ardMean b s q2 = b * s * (q1 - q2) := by
  unfold ardMean
  rw [<- Int.mul_sub (b * s) q1 q2]

theorem proxyDiff_exact (b w : Int) : proxyDiff (b * w) b w = 0 :=
  Int.sub_self (b * w)

theorem proxyDiff_shift (nu b w s : Int) : proxyDiff (nu + s) b w = proxyDiff nu b w + s := by
  unfold proxyDiff
  rw [@Int.sub_eq_add_neg (nu + s) (b * w), @Int.sub_eq_add_neg nu (b * w)]
  rw [Int.add_assoc nu s (-(b * w)), Int.add_comm s (-(b * w)), <- Int.add_assoc nu (-(b * w)) s]

theorem proxySlackSq_nonneg {nu b w d eps : Int}
    (h1 : -(d * eps) <= nu - b * w) (h2 : nu - b * w <= d * eps) :
    0 <= proxySlackSq nu b w d eps := by
  unfold proxySlackSq
  have hf : (d * eps) * (d * eps) - (nu - b * w) * (nu - b * w) =
      (d * eps - (nu - b * w)) * (d * eps + (nu - b * w)) := by
    rw [Int.sub_mul (d * eps) (nu - b * w) (d * eps + (nu - b * w))]
    rw [Int.mul_add (d * eps) (d * eps) (nu - b * w), Int.mul_add (nu - b * w) (d * eps) (nu - b * w)]
    rw [Int.mul_comm (nu - b * w) (d * eps)]
    rw [@Int.sub_eq_add_neg ((d * eps) * (d * eps) + (d * eps) * (nu - b * w)) ((d * eps) * (nu - b * w) + (nu - b * w) * (nu - b * w))]
    rw [@Int.neg_add ((d * eps) * (nu - b * w)) ((nu - b * w) * (nu - b * w))]
    rw [Int.add_assoc ((d * eps) * (d * eps)) ((d * eps) * (nu - b * w)) (-((d * eps) * (nu - b * w)) + -((nu - b * w) * (nu - b * w)))]
    rw [<- Int.add_assoc ((d * eps) * (nu - b * w)) (-((d * eps) * (nu - b * w))) (-((nu - b * w) * (nu - b * w)))]
    rw [Int.add_right_neg, Int.zero_add]
    rw [<- @Int.sub_eq_add_neg ((d * eps) * (d * eps)) ((nu - b * w) * (nu - b * w))]
  rw [hf]
  have ha : 0 <= d * eps - (nu - b * w) := Int.sub_nonneg_of_le h2
  have hb : 0 <= d * eps + (nu - b * w) := by
    have hn := Int.add_le_add_left h1 (d * eps)
    rw [Int.add_right_neg] at hn
    exact hn
  exact Int.mul_nonneg ha hb

theorem proxySlackSq_exact_bound (nu b w : Int) :
    proxySlackSq nu b w 1 (nu - b * w) = 0 := by
  unfold proxySlackSq
  rw [Int.one_mul]
  exact Int.sub_self ((nu - b * w) * (nu - b * w))

theorem proxySlackSq_even_diff (nu b w d eps : Int) :
    proxySlackSq (2 * (b * w) - nu) b w d eps = proxySlackSq nu b w d eps := by
  unfold proxySlackSq
  have hd : 2 * (b * w) - nu - b * w = -(nu - b * w) := by
    rw [Int.two_mul (b * w), @Int.sub_eq_add_neg (b * w + b * w) nu]
    rw [@Int.sub_eq_add_neg (b * w + b * w + -nu) (b * w)]
    rw [Int.add_assoc (b * w) (b * w) (-nu), Int.add_comm (b * w) (b * w + -nu)]
    rw [Int.add_assoc (b * w + -nu) (b * w) (-(b * w)), Int.add_right_neg, Int.add_zero]
    rw [@Int.sub_eq_add_neg nu (b * w), @Int.neg_add nu (-(b * w)), Int.neg_neg, Int.add_comm (-nu) (b * w)]
  rw [hd, Int.neg_mul_neg]

theorem cvDenom_at_zero : cvDenom 0 = 16 := by
  unfold cvDenom
  rw [Int.add_zero, Int.mul_one]

theorem cvDenom_ge_sixteen {uV : Int} (hu : 0 <= uV) : 16 <= cvDenom uV := by
  unfold cvDenom
  have h1 : 1 <= 1 + uV := by
    have h := Int.add_le_add_left hu 1
    rw [Int.add_zero] at h
    exact h
  have h2 := Int.mul_le_mul_of_nonneg_left h1 (by decide : (0 : Int) <= 16)
  rw [Int.mul_one] at h2
  exact h2

theorem cvDenom_pos {uV : Int} (hu : 0 <= uV) : 0 < cvDenom uV :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 16) (cvDenom_ge_sixteen hu)

theorem cvDenom_mono {u1 u2 : Int} (h : u1 <= u2) : cvDenom u1 <= cvDenom u2 := by
  unfold cvDenom
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left h 1) (by decide : (0 : Int) <= 16)

theorem cvDenom_step (uV : Int) : cvDenom (uV + 1) = cvDenom uV + 16 := by
  unfold cvDenom
  rw [<- Int.add_assoc 1 uV 1, Int.mul_add 16 (1 + uV) 1, Int.mul_one]

theorem tailQuad_nonneg (x d eps : Int) : 0 <= tailQuad x d eps := by
  unfold tailQuad
  exact Int.add_nonneg (ard_sq_nonneg x) (Int.mul_nonneg (ard_sq_nonneg d) (ard_sq_nonneg eps))

theorem tailQuad_ge_xSq (x d eps : Int) : x * x <= tailQuad x d eps := by
  unfold tailQuad
  have h := Int.add_le_add_left (Int.mul_nonneg (ard_sq_nonneg d) (ard_sq_nonneg eps)) (x * x)
  rw [Int.add_zero] at h
  exact h

theorem tailQuad_even_x (x d eps : Int) : tailQuad (-x) d eps = tailQuad x d eps := by
  unfold tailQuad
  rw [Int.neg_mul_neg]

end ArdCommunityCalibBound
