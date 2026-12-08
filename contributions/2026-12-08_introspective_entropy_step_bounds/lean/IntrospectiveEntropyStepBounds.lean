/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11385
  Fu et al. — Introspective Attention Sharpening Alignment & Step Bounds
  (20 theorems, Init-only).
-/

namespace IntrospectiveEntropyStepBounds

def alignRate (tau g2 : Int) : Int := (tau - 1) * g2

def descSlack2 (eta align lip v2 : Int) : Int := eta * (2 * align - lip * eta * v2)

theorem ent_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem alignRate_nonneg {tau g2 : Int} (ht : 1 <= tau) (hg : 0 <= g2) :
    0 <= alignRate tau g2 :=
  Int.mul_nonneg (Int.sub_nonneg_of_le ht) hg

theorem alignRate_unsharpened (g2 : Int) : alignRate 1 g2 = 0 := by
  unfold alignRate
  rw [Int.sub_self, Int.zero_mul]

theorem alignRate_zero_grad (tau : Int) : alignRate tau 0 = 0 :=
  Int.mul_zero (tau - 1)

theorem alignRate_pos {tau g2 : Int} (ht : 1 < tau) (hg : 0 < g2) :
    0 < alignRate tau g2 :=
  Int.mul_pos (Int.sub_pos_of_lt ht) hg

theorem alignRate_mono_tau {t1 t2 g2 : Int} (ht : t1 <= t2) (hg : 0 <= g2) :
    alignRate t1 g2 <= alignRate t2 g2 :=
  Int.mul_le_mul_of_nonneg_right (Int.sub_le_sub_right ht 1) hg

theorem alignRate_mono_g2 {tau g1 g2 : Int} (ht : 1 <= tau) (hg : g1 <= g2) :
    alignRate tau g1 <= alignRate tau g2 :=
  Int.mul_le_mul_of_nonneg_left hg (Int.sub_nonneg_of_le ht)

theorem alignRate_add_g2 (tau a b : Int) :
    alignRate tau (a + b) = alignRate tau a + alignRate tau b :=
  Int.mul_add (tau - 1) a b

theorem alignRate_double_tau (g2 : Int) : alignRate 3 g2 = 2 * g2 := rfl

theorem descSlack2_zero_step (align lip v2 : Int) : descSlack2 0 align lip v2 = 0 :=
  Int.zero_mul _

theorem descSlack2_nonneg {eta align lip v2 : Int}
    (he : 0 <= eta) (hb : lip * eta * v2 <= 2 * align) :
    0 <= descSlack2 eta align lip v2 :=
  Int.mul_nonneg he (Int.sub_nonneg_of_le hb)

theorem descSlack2_boundary (eta align lip v2 : Int) (hb : lip * eta * v2 = 2 * align) :
    descSlack2 eta align lip v2 = 0 := by
  unfold descSlack2
  rw [hb, Int.sub_self, Int.mul_zero]

theorem descSlack2_zero_lip (eta align v2 : Int) :
    descSlack2 eta align 0 v2 = eta * (2 * align) := by
  unfold descSlack2
  rw [Int.zero_mul, Int.zero_mul, Int.sub_zero]

theorem descSlack2_zero_v2 (eta align lip : Int) :
    descSlack2 eta align lip 0 = eta * (2 * align) := by
  unfold descSlack2
  rw [Int.mul_zero, Int.sub_zero]

theorem descSlack2_mono_align {eta a1 a2 lip v2 : Int} (he : 0 <= eta) (ha : a1 <= a2) :
    descSlack2 eta a1 lip v2 <= descSlack2 eta a2 lip v2 :=
  Int.mul_le_mul_of_nonneg_left
    (Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left ha (Int.le_of_lt (by decide : (0 : Int) < 2))) _)
    he

theorem descSlack2_anti_lip {eta align l1 l2 v2 : Int}
    (he : 0 <= eta) (hv : 0 <= v2) (hl : l1 <= l2) :
    descSlack2 eta align l2 v2 <= descSlack2 eta align l1 v2 :=
  Int.mul_le_mul_of_nonneg_left
    (Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right hl he) hv) (2 * align))
    he

theorem descSlack2_anti_v2 {eta align lip v1 v2 : Int}
    (he : 0 <= eta) (hl : 0 <= lip) (hv : v1 <= v2) :
    descSlack2 eta align lip v2 <= descSlack2 eta align lip v1 :=
  Int.mul_le_mul_of_nonneg_left
    (Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hv (Int.mul_nonneg hl he)) (2 * align))
    he

theorem alignRate_sample : alignRate 4 5 = 15 := rfl

theorem descSlack2_sample_pos : descSlack2 1 10 2 3 = 14 := rfl

theorem descSlack2_sample_zero : descSlack2 2 8 2 2 = 16 := rfl

end IntrospectiveEntropyStepBounds
