/-
  arXiv:2612.10879 — Noise Forcing Shared-Noising Variance & Pinsker Error Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace NoiseForcingKlContraction

def sharedRemVar (s a t : Int) : Int := s * s - (a * t) * (a * t)

def totalNoiseVar (s a t : Int) : Int := (a * t) * (a * t) + sharedRemVar s a t

def marginGap (s t : Int) : Int := s * (1 - t) - (1 - s) * t

def teacherErr2 (r1 r2 m1 m2 : Int) : Int := (r1 - m1) * (r1 - m1) + (r2 - m2) * (r2 - m2)

def pinskerSlack2 (eq ep mSq kl2 : Int) : Int := mSq * kl2 - 2 * (eq - ep) * (eq - ep)

theorem nf_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem totalNoiseVar_exact (s a t : Int) : totalNoiseVar s a t = s * s := by
  unfold totalNoiseVar sharedRemVar
  rw [Int.add_comm ((a * t) * (a * t)) (s * s - (a * t) * (a * t))]
  exact Int.sub_add_cancel (s * s) ((a * t) * (a * t))

theorem marginGap_exact (s t : Int) : marginGap s t = s - t := by
  unfold marginGap
  rw [Int.mul_sub s 1 t, Int.mul_one, Int.sub_mul 1 s t, Int.one_mul]
  rw [@Int.sub_eq_add_neg (s - s * t) (t - s * t), @Int.sub_eq_add_neg s (s * t), @Int.sub_eq_add_neg t (s * t)]
  rw [@Int.neg_add t (-(s * t)), Int.neg_neg]
  rw [Int.add_assoc s (-(s * t)) (-t + s * t), Int.add_comm (-(s * t)) (-t + s * t)]
  rw [Int.add_assoc (-t) (s * t) (-(s * t)), Int.add_right_neg, Int.add_zero]
  rw [<- @Int.sub_eq_add_neg s t]

theorem marginGap_pos {s t : Int} (h : t < s) : 0 < marginGap s t := by
  rw [marginGap_exact]
  exact Int.sub_pos.mpr h

theorem sharedRemVar_nonneg {s a t : Int} (h1 : -(s) <= a * t) (h2 : a * t <= s) :
    0 <= sharedRemVar s a t := by
  unfold sharedRemVar
  have hf : s * s - (a * t) * (a * t) = (s - a * t) * (s + a * t) := by
    rw [Int.sub_mul s (a * t) (s + a * t), Int.mul_add s s (a * t), Int.mul_add (a * t) s (a * t)]
    rw [Int.mul_comm (a * t) s]
    rw [@Int.sub_eq_add_neg (s * s + s * (a * t)) (s * (a * t) + (a * t) * (a * t))]
    rw [@Int.neg_add (s * (a * t)) ((a * t) * (a * t))]
    rw [Int.add_assoc (s * s) (s * (a * t)) (-(s * (a * t)) + -((a * t) * (a * t)))]
    rw [<- Int.add_assoc (s * (a * t)) (-(s * (a * t))) (-((a * t) * (a * t))), Int.add_right_neg, Int.zero_add]
    rw [<- @Int.sub_eq_add_neg (s * s) ((a * t) * (a * t))]
  rw [hf]
  have hp : 0 <= s + a * t := by
    have ha := Int.add_le_add_left h1 s
    rw [Int.add_right_neg] at ha
    exact ha
  exact Int.mul_nonneg (Int.sub_nonneg_of_le h2) hp

theorem sharedRemVar_zero_t (s a : Int) : sharedRemVar s a 0 = s * s := by
  unfold sharedRemVar
  rw [Int.mul_zero, Int.zero_mul, Int.sub_zero]

theorem sharedRemVar_zero_a (s t : Int) : sharedRemVar s 0 t = s * s := by
  unfold sharedRemVar
  rw [Int.zero_mul, Int.zero_mul, Int.sub_zero]

theorem sharedRemVar_le_sSq (s a t : Int) : sharedRemVar s a t <= s * s := by
  unfold sharedRemVar
  rw [@Int.sub_eq_add_neg (s * s) ((a * t) * (a * t))]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg (nf_sq_nonneg (a * t))) (s * s)
  rw [Int.add_zero] at h
  exact h

theorem sharedRemVar_mono_sSq {s1 s2 a t : Int} (hs : s1 * s1 <= s2 * s2) :
    sharedRemVar s1 a t <= sharedRemVar s2 a t :=
  Int.sub_le_sub_right hs ((a * t) * (a * t))

theorem sharedRemVar_even_a (s a t : Int) : sharedRemVar s (-a) t = sharedRemVar s a t := by
  unfold sharedRemVar
  rw [Int.neg_mul, Int.neg_mul_neg]

theorem teacherErr2_nonneg (r1 r2 m1 m2 : Int) : 0 <= teacherErr2 r1 r2 m1 m2 :=
  Int.add_nonneg (nf_sq_nonneg (r1 - m1)) (nf_sq_nonneg (r2 - m2))

theorem teacherErr2_exact (m1 m2 : Int) : teacherErr2 m1 m2 m1 m2 = 0 := by
  unfold teacherErr2
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem teacherErr2_symm (r1 r2 m1 m2 : Int) :
    teacherErr2 m1 m2 r1 r2 = teacherErr2 r1 r2 m1 m2 := by
  unfold teacherErr2
  have hf : forall x y : Int, (y - x) * (y - x) = (x - y) * (x - y) := by
    intro x y
    have hs : y - x = -(x - y) := by
      rw [@Int.sub_eq_add_neg y x, @Int.sub_eq_add_neg x y, @Int.neg_add x (-y), Int.neg_neg, Int.add_comm (-x) y]
    rw [hs, Int.neg_mul_neg]
  rw [hf r1 m1, hf r2 m2]

theorem teacherErr2_shift (r1 r2 m1 m2 c1 c2 : Int) :
    teacherErr2 (r1 + c1) (r2 + c2) (m1 + c1) (m2 + c2) = teacherErr2 r1 r2 m1 m2 := by
  unfold teacherErr2
  have hs : forall x y c : Int, (x + c) - (y + c) = x - y := by
    intro x y c
    rw [@Int.sub_eq_add_neg (x + c) (y + c), @Int.neg_add y c]
    rw [Int.add_assoc x c (-y + -c), Int.add_comm c (-y + -c)]
    rw [Int.add_assoc (-y) (-c) c, Int.add_left_neg, Int.add_zero, <- @Int.sub_eq_add_neg x y]
  rw [hs r1 m1 c1, hs r2 m2 c2]

theorem teacherErr2_scale (k r1 r2 m1 m2 : Int) :
    teacherErr2 (k * r1) (k * r2) (k * m1) (k * m2) = k * k * teacherErr2 r1 r2 m1 m2 := by
  unfold teacherErr2
  have hk : forall x y : Int, (k * x - k * y) * (k * x - k * y) = (k * k) * ((x - y) * (x - y)) := by
    intro x y
    rw [<- Int.mul_sub k x y, Int.mul_assoc k (x - y) (k * (x - y)), Int.mul_comm (x - y) (k * (x - y))]
    rw [Int.mul_assoc k (x - y) (x - y), <- Int.mul_assoc k k ((x - y) * (x - y))]
  rw [hk r1 m1, hk r2 m2, <- Int.mul_add (k * k) ((r1 - m1) * (r1 - m1)) ((r2 - m2) * (r2 - m2))]

theorem pinskerSlack2_exact_eq (e mSq kl2 : Int) :
    pinskerSlack2 e e mSq kl2 = mSq * kl2 := by
  unfold pinskerSlack2
  rw [Int.sub_self, Int.mul_zero, Int.sub_zero]

theorem pinskerSlack2_nonneg_eq {e mSq kl2 : Int} (hm : 0 <= mSq) (hk : 0 <= kl2) :
    0 <= pinskerSlack2 e e mSq kl2 := by
  rw [pinskerSlack2_exact_eq]
  exact Int.mul_nonneg hm hk

theorem pinskerSlack2_mono_kl {eq ep mSq k1 k2 : Int} (hm : 0 <= mSq) (hk : k1 <= k2) :
    pinskerSlack2 eq ep mSq k1 <= pinskerSlack2 eq ep mSq k2 :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hk hm) (2 * (eq - ep) * (eq - ep))

theorem pinskerSlack2_symm (eq ep mSq kl2 : Int) :
    pinskerSlack2 ep eq mSq kl2 = pinskerSlack2 eq ep mSq kl2 := by
  unfold pinskerSlack2
  have hs : ep - eq = -(eq - ep) := by
    rw [@Int.sub_eq_add_neg ep eq, @Int.sub_eq_add_neg eq ep, @Int.neg_add eq (-ep), Int.neg_neg, Int.add_comm (-eq) ep]
  rw [hs, Int.mul_assoc 2 (-(eq - ep)) (-(eq - ep)), Int.neg_mul_neg, <- Int.mul_assoc 2 (eq - ep) (eq - ep)]

theorem pinskerSlack2_zero_kl (eq ep mSq : Int) :
    pinskerSlack2 eq ep mSq 0 = -(2 * (eq - ep) * (eq - ep)) := by
  unfold pinskerSlack2
  rw [Int.mul_zero, Int.zero_sub]

end NoiseForcingKlContraction
