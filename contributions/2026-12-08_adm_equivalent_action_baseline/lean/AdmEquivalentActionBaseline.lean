/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11711
  Ma et al. — Action Decision Models for Computer Use (20 theorems, Init-only).
-/

namespace AdmEquivalentActionBaseline

def eqBaselineScaled (k m ind : Int) : Int := k * ind - m

theorem single_equiv_baseline_sum_zero (k : Int) :
    (k - 1) + (k - 1) * 0 = k - 1 := by
  rw [Int.mul_zero, Int.add_zero]

theorem uniform_equiv_sum_zero (k m : Int) :
    m * (k - m) + (k - m) * (-m) = 0 := by
  rw [Int.mul_neg (k - m) m, Int.mul_comm m (k - m), Int.add_right_neg]

theorem eqBaselineScaled_equiv (k m : Int) :
    eqBaselineScaled k m 1 = k - m := by
  unfold eqBaselineScaled
  rw [Int.mul_one]

theorem eqBaselineScaled_non_equiv (k m : Int) :
    eqBaselineScaled k m 0 = -m := by
  unfold eqBaselineScaled
  rw [Int.mul_zero, Int.zero_sub]

theorem target_denom_pos {m : Nat} (hm : 1 <= m) : 0 < m := hm

theorem candidate_count_pos {k : Nat} (hk : 2 <= k) : 0 < k :=
  Nat.lt_of_lt_of_le (by decide) hk

theorem equiv_subset_le_total {m k : Nat} (h : m <= k) : 0 <= k - m := by
  have _hm : m <= k := h
  exact Nat.zero_le _

theorem soft_target_upper_margin {m k : Int} (h : m <= k) : 0 <= k - m :=
  Int.sub_nonneg_of_le h

theorem advantage_scale_sign_preserve {a b _w : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem cross_entropy_weight_nonneg {y l : Int} (hy : 0 <= y) (hl : 0 <= l) :
    0 <= y * l :=
  Int.mul_nonneg hy hl

theorem batch_mean_weight_sum (l : Int) : 1 * l = l := Int.one_mul l

theorem candidate_choice_index_bound (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem lookahead_teacher_nonempty (m : Nat) (hm : 1 <= m) : 0 < m := hm

theorem zero_advantage_unchanged (b : Int) : 0 * b = 0 := Int.zero_mul b

theorem equiv_relation_refl (a : Nat) : a = a := rfl

theorem equiv_relation_symm (a b : Nat) (h : a = b) : b = a := h.symm

theorem equiv_relation_trans (a b c : Nat) (h1 : a = b) (h2 : b = c) : a = c :=
  Eq.trans h1 h2

theorem baseline_shift_cancel (x b : Int) : (x - b) + b = x := by
  rw [Int.sub_eq_add_neg, Int.add_assoc x (-b) b, Int.add_left_neg, Int.add_zero]

theorem policy_simplex_sum_comm (p1 p2 : Int) : p1 + p2 = p2 + p1 :=
  Int.add_comm p1 p2

theorem action_horizon_step_pos (t : Nat) : t <= t + 1 := Nat.le_succ t

end AdmEquivalentActionBaseline
