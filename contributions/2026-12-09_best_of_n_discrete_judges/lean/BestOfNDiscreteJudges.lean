/-
  arXiv:2612.10757 — Best-of-N Discrete Judges Abel Summation & Ceiling Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BestOfNDiscreteJudges

def expQ3 (f0 f1 _f2 s m0 m1 m2 : Int) : Int :=
  f0 * m0 + (f1 - f0) * m1 + (s - f1) * m2
def abel3 (f0 f1 s m0 m1 m2 : Int) : Int :=
  s * m2 - (f0 * (m1 - m0) + f1 * (m2 - m1))

private theorem abel_step_pair (f mA mB : Int) :
    f * mA - f * mB = -(f * (mB - mA)) := by
  rw [Int.mul_sub f mB mA, Int.neg_sub]

theorem abel3_identity (f0 f1 m0 m1 m2 s : Int) :
    expQ3 f0 f1 f1 s m0 m1 m2 = abel3 f0 f1 s m0 m1 m2 := by
  unfold expQ3 abel3
  rw [Int.sub_mul f1 f0 m1, Int.sub_mul s f1 m2]
  rw [Int.mul_sub f0 m1 m0, Int.mul_sub f1 m2 m1]
  have hleft :
      f0 * m0 + (f1 * m1 - f0 * m1) + (s * m2 - f1 * m2) =
      s * m2 + ((f0 * m0 - f0 * m1) + (f1 * m1 - f1 * m2)) := by
    have a1 : f1 * m1 - f0 * m1 = f1 * m1 + -(f0 * m1) := Int.sub_eq_add_neg
    have a2 : s * m2 - f1 * m2 = s * m2 + -(f1 * m2) := Int.sub_eq_add_neg
    have a3 : f0 * m0 - f0 * m1 = f0 * m0 + -(f0 * m1) := Int.sub_eq_add_neg
    have a4 : f1 * m1 - f1 * m2 = f1 * m1 + -(f1 * m2) := Int.sub_eq_add_neg
    rw [a1, a2, a3, a4]
    rw [Int.add_comm (f1 * m1) (-(f0 * m1)), ← Int.add_assoc (f0 * m0) (-(f0 * m1)) (f1 * m1)]
    rw [Int.add_assoc (f0 * m0 + -(f0 * m1)) (f1 * m1) (s * m2 + -(f1 * m2))]
    rw [Int.add_comm (f1 * m1) (s * m2 + -(f1 * m2)), Int.add_assoc (s * m2) (-(f1 * m2)) (f1 * m1)]
    rw [Int.add_comm (-(f1 * m2)) (f1 * m1)]
    rw [← Int.add_assoc (f0 * m0 + -(f0 * m1)) (s * m2) (f1 * m1 + -(f1 * m2))]
    rw [Int.add_comm (f0 * m0 + -(f0 * m1)) (s * m2)]
    rw [Int.add_assoc (s * m2) (f0 * m0 + -(f0 * m1)) (f1 * m1 + -(f1 * m2))]
  have hright :
      s * m2 - (f0 * m1 - f0 * m0 + (f1 * m2 - f1 * m1)) =
      s * m2 + ((f0 * m0 - f0 * m1) + (f1 * m1 - f1 * m2)) := by
    have b1 : s * m2 - (f0 * m1 - f0 * m0 + (f1 * m2 - f1 * m1)) =
        s * m2 + -(f0 * m1 - f0 * m0 + (f1 * m2 - f1 * m1)) := Int.sub_eq_add_neg
    rw [b1, Int.neg_add, Int.neg_sub, Int.neg_sub]
  rw [hleft, hright]

theorem exp_q3_le_top {f0 f1 s m0 m1 m2 : Int}
    (hf0 : 0 <= f0) (hf01 : f0 <= f1) (_hf1s : f1 <= s)
    (hm0 : m0 <= m2) (hm1 : m1 <= m2) :
    expQ3 f0 f1 f1 s m0 m1 m2 <= s * m2 := by
  unfold expQ3
  have t0 : f0 * m0 <= f0 * m2 := Int.mul_le_mul_of_nonneg_left hm0 hf0
  have t1 : (f1 - f0) * m1 <= (f1 - f0) * m2 := Int.mul_le_mul_of_nonneg_left hm1 (Int.sub_nonneg.mpr hf01)
  have t2 : (s - f1) * m2 <= (s - f1) * m2 := Int.le_refl ((s - f1) * m2)
  have hsum : f0 * m0 + (f1 - f0) * m1 + (s - f1) * m2 <= f0 * m2 + (f1 - f0) * m2 + (s - f1) * m2 :=
    Int.add_le_add (Int.add_le_add t0 t1) t2
  have htel : f0 * m2 + (f1 - f0) * m2 + (s - f1) * m2 = s * m2 := by
    rw [← Int.add_mul, ← Int.add_sub_assoc, Int.add_comm f0 f1, Int.add_sub_cancel]
    rw [← Int.add_mul, ← Int.add_sub_assoc, Int.add_comm f1 s, Int.add_sub_cancel]
  rw [← htel]
  exact hsum

theorem exp_q3_ge_bottom {f0 f1 s m0 m1 m2 : Int}
    (_hf0 : 0 <= f0) (hf01 : f0 <= f1) (hf1s : f1 <= s)
    (hm1 : m0 <= m1) (hm2 : m0 <= m2) :
    s * m0 <= expQ3 f0 f1 f1 s m0 m1 m2 := by
  unfold expQ3
  have t0 : f0 * m0 <= f0 * m0 := Int.le_refl (f0 * m0)
  have t1 : (f1 - f0) * m0 <= (f1 - f0) * m1 := Int.mul_le_mul_of_nonneg_left hm1 (Int.sub_nonneg.mpr hf01)
  have t2 : (s - f1) * m0 <= (s - f1) * m2 := Int.mul_le_mul_of_nonneg_left hm2 (Int.sub_nonneg.mpr hf1s)
  have hsum : f0 * m0 + (f1 - f0) * m0 + (s - f1) * m0 <= f0 * m0 + (f1 - f0) * m1 + (s - f1) * m2 :=
    Int.add_le_add (Int.add_le_add t0 t1) t2
  have htel : f0 * m0 + (f1 - f0) * m0 + (s - f1) * m0 = s * m0 := by
    rw [← Int.add_mul, ← Int.add_sub_assoc, Int.add_comm f0 f1, Int.add_sub_cancel]
    rw [← Int.add_mul, ← Int.add_sub_assoc, Int.add_comm f1 s, Int.add_sub_cancel]
  rw [← htel]
  exact hsum

theorem exp_q3_ceiling_gap_bound {f0 f1 s m0 m1 m2 : Int}
    (_hf0 : 0 <= f0) (hf01 : f0 <= f1) (hm01 : m0 <= m1) (_hm12 : m1 <= m2) :
    s * m2 - expQ3 f0 f1 f1 s m0 m1 m2 <= f1 * (m2 - m0) := by
  rw [abel3_identity]
  unfold abel3
  have hs : s * m2 - (s * m2 - (f0 * (m1 - m0) + f1 * (m2 - m1))) =
      f0 * (m1 - m0) + f1 * (m2 - m1) := by
    have h1 : s * m2 - (s * m2 - (f0 * (m1 - m0) + f1 * (m2 - m1))) =
        s * m2 + -(s * m2 - (f0 * (m1 - m0) + f1 * (m2 - m1))) := Int.sub_eq_add_neg
    have h2 : (f0 * (m1 - m0) + f1 * (m2 - m1)) - s * m2 =
        (f0 * (m1 - m0) + f1 * (m2 - m1)) + -(s * m2) := Int.sub_eq_add_neg
    rw [h1, Int.neg_sub, h2]
    rw [Int.add_comm (f0 * (m1 - m0) + f1 * (m2 - m1)) (-(s * m2))]
    rw [← Int.add_assoc (s * m2) (-(s * m2)) (f0 * (m1 - m0) + f1 * (m2 - m1))]
    rw [Int.add_right_neg, Int.zero_add]
  rw [hs]
  have hle : f0 * (m1 - m0) <= f1 * (m1 - m0) := Int.mul_le_mul_of_nonneg_right hf01 (Int.sub_nonneg.mpr hm01)
  have hsum : f0 * (m1 - m0) + f1 * (m2 - m1) <= f1 * (m1 - m0) + f1 * (m2 - m1) :=
    Int.add_le_add_right hle (f1 * (m2 - m1))
  have htel : f1 * (m1 - m0) + f1 * (m2 - m1) = f1 * (m2 - m0) := by
    rw [← Int.mul_add]
    have hmc : (m1 - m0) + (m2 - m1) = m2 - m0 := by
      have c1 : m1 - m0 = m1 + -m0 := Int.sub_eq_add_neg
      have c2 : m2 - m1 = m2 + -m1 := Int.sub_eq_add_neg
      rw [c1, c2]
      rw [Int.add_comm m1 (-m0), Int.add_assoc (-m0) m1 (m2 + -m1), Int.add_comm m1 (m2 + -m1)]
      rw [Int.add_assoc m2 (-m1) m1, Int.add_left_neg, Int.add_zero, Int.add_comm (-m0) m2]
      exact (Int.sub_eq_add_neg).symm
    rw [hmc]
  rw [← htel]
  exact hsum

theorem abel3_zero_f0_f1 (s m0 m1 m2 : Int) : abel3 0 0 s m0 m1 m2 = s * m2 := by
  unfold abel3
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero, Int.sub_zero]

theorem exp_q3_const_rubric (f0 f1 f2 s m : Int) :
    expQ3 f0 f1 f2 s m m m = s * m := by
  unfold expQ3
  rw [← Int.add_mul, ← Int.add_sub_assoc, Int.add_comm f0 f1, Int.add_sub_cancel]
  rw [← Int.add_mul, ← Int.add_sub_assoc, Int.add_comm f1 s, Int.add_sub_cancel]

theorem exp_q3_monotone_m0 {f0 f1 f2 s m0a m0b m1 m2 : Int}
    (hf : 0 <= f0) (hm : m0a <= m0b) :
    expQ3 f0 f1 f2 s m0a m1 m2 <= expQ3 f0 f1 f2 s m0b m1 m2 := by
  unfold expQ3
  exact Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hm hf) _) _

theorem exp_q3_monotone_m1 {f0 f1 f2 s m0 m1a m1b m2 : Int}
    (hf : f0 <= f1) (hm : m1a <= m1b) :
    expQ3 f0 f1 f2 s m0 m1a m2 <= expQ3 f0 f1 f2 s m0 m1b m2 := by
  unfold expQ3
  exact Int.add_le_add_right (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hm (Int.sub_nonneg.mpr hf)) _) _

theorem exp_q3_monotone_m2 {f0 f1 f2 s m0 m1 m2a m2b : Int}
    (hf : f1 <= s) (hm : m2a <= m2b) :
    expQ3 f0 f1 f2 s m0 m1 m2a <= expQ3 f0 f1 f2 s m0 m1 m2b := by
  unfold expQ3
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hm (Int.sub_nonneg.mpr hf)) _

theorem exp_q3_all_bottom (s m0 m1 m2 : Int) :
    expQ3 s s s s m0 m1 m2 = s * m0 := by
  unfold expQ3
  rw [Int.sub_self, Int.zero_mul, Int.add_zero, Int.zero_mul, Int.add_zero]

theorem exp_q3_all_top (s m0 m1 m2 : Int) :
    expQ3 0 0 0 s m0 m1 m2 = s * m2 := by
  unfold expQ3
  rw [Int.zero_mul, Int.sub_self, Int.zero_mul, Int.add_zero, Int.zero_add, Int.sub_zero]

theorem exp_q3_nonneg {f0 f1 s m0 m1 m2 : Int}
    (hf0 : 0 <= f0) (hf01 : f0 <= f1) (hf1s : f1 <= s)
    (hm0 : 0 <= m0) (hm1 : 0 <= m1) (hm2 : 0 <= m2) :
    0 <= expQ3 f0 f1 f1 s m0 m1 m2 := by
  unfold expQ3
  exact Int.add_nonneg
    (Int.add_nonneg (Int.mul_nonneg hf0 hm0) (Int.mul_nonneg (Int.sub_nonneg.mpr hf01) hm1))
    (Int.mul_nonneg (Int.sub_nonneg.mpr hf1s) hm2)

theorem abel3_drop_nonneg {f0 f1 s m0 m1 m2 : Int}
    (hf0 : 0 <= f0) (hf1 : 0 <= f1) (hm01 : m0 <= m1) (hm12 : m1 <= m2) :
    abel3 f0 f1 s m0 m1 m2 <= s * m2 := by
  unfold abel3
  exact Int.sub_le_self (s * m2)
    (Int.add_nonneg (Int.mul_nonneg hf0 (Int.sub_nonneg.mpr hm01)) (Int.mul_nonneg hf1 (Int.sub_nonneg.mpr hm12)))

theorem exp_q3_scale_s (k f0 f1 f2 s m0 m1 m2 : Int) :
    expQ3 (k * f0) (k * f1) (k * f2) (k * s) m0 m1 m2 =
      k * expQ3 f0 f1 f2 s m0 m1 m2 := by
  unfold expQ3
  rw [← Int.mul_sub k f1 f0, ← Int.mul_sub k s f1]
  rw [Int.mul_assoc k f0 m0, Int.mul_assoc k (f1 - f0) m1, Int.mul_assoc k (s - f1) m2]
  rw [← Int.mul_add k (f0 * m0) ((f1 - f0) * m1), ← Int.mul_add k (f0 * m0 + (f1 - f0) * m1) ((s - f1) * m2)]

theorem exp_q3_shift_m (f0 f1 s m0 m1 m2 c : Int) :
    expQ3 f0 f1 f1 s (m0 + c) (m1 + c) (m2 + c) =
      expQ3 f0 f1 f1 s m0 m1 m2 + s * c := by
  unfold expQ3
  rw [Int.mul_add f0 m0 c, Int.mul_add (f1 - f0) m1 c, Int.mul_add (s - f1) m2 c]
  have htel : f0 * c + (f1 - f0) * c + (s - f1) * c = s * c := by
    rw [← Int.add_mul, ← Int.add_sub_assoc, Int.add_comm f0 f1, Int.add_sub_cancel]
    rw [← Int.add_mul, ← Int.add_sub_assoc, Int.add_comm f1 s, Int.add_sub_cancel]
  rw [← htel]
  rw [Int.add_assoc (f0 * m0) (f0 * c) ((f1 - f0) * m1 + (f1 - f0) * c)]
  rw [Int.add_comm (f0 * c) ((f1 - f0) * m1 + (f1 - f0) * c)]
  rw [Int.add_assoc ((f1 - f0) * m1) ((f1 - f0) * c) (f0 * c)]
  rw [← Int.add_assoc (f0 * m0) ((f1 - f0) * m1) ((f1 - f0) * c + f0 * c)]
  rw [Int.add_comm ((f1 - f0) * c) (f0 * c)]
  rw [Int.add_assoc (f0 * m0 + (f1 - f0) * m1) (f0 * c + (f1 - f0) * c) ((s - f1) * m2 + (s - f1) * c)]
  rw [Int.add_comm (f0 * c + (f1 - f0) * c) ((s - f1) * m2 + (s - f1) * c)]
  rw [Int.add_assoc ((s - f1) * m2) ((s - f1) * c) (f0 * c + (f1 - f0) * c)]
  rw [← Int.add_assoc (f0 * m0 + (f1 - f0) * m1) ((s - f1) * m2) ((s - f1) * c + (f0 * c + (f1 - f0) * c))]
  rw [Int.add_comm ((s - f1) * c) (f0 * c + (f1 - f0) * c)]

theorem top_mass_complement_nonneg {fprev s : Int} (h : fprev <= s) : 0 <= s - fprev :=
  Int.sub_nonneg.mpr h

theorem ceiling_power_monotone {r1 r2 bound : Int} (hb : 0 <= bound) (hr : r1 <= r2) :
    bound * r1 <= bound * r2 :=
  Int.mul_le_mul_of_nonneg_left hr hb

theorem prob_gap_zero_of_certain (span : Int) : span * (0 : Int) = 0 := Int.mul_zero span

theorem exp_q3_two_point (f0 s m0 m1 : Int) :
    expQ3 f0 f0 f0 s m0 m1 m1 = f0 * m0 + (s - f0) * m1 := by
  unfold expQ3
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem abel3_at_single_point (f0 f1 s m : Int) : abel3 f0 f1 s m m m = s * m := by
  unfold abel3
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.sub_zero]

end BestOfNDiscreteJudges
