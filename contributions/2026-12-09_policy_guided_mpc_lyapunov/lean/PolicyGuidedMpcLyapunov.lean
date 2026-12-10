-- PolicyGuidedMpcLyapunov.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10043

namespace PolicyGuidedMpcLyapunov

def horizon2Cost (g l0 l1 vf : Int) : Int := l0 + g * l1 + g * g * vf

def shifted2Cost (l1 lTerm vfNext : Int) (g : Int) : Int :=
  l1 + g * lTerm + g * g * vfNext

def clfResidual (lTerm g vfNext vf : Int) : Int := lTerm + g * vfNext - vf

def bellmanStep (l g jNext : Int) : Int := l + g * jNext

theorem shifted2_exact_identity (g l0 l1 lTerm vf vfNext : Int) :
    g * shifted2Cost l1 lTerm vfNext g -
      (horizon2Cost g l0 l1 vf - l0 + g * g * clfResidual lTerm g vfNext vf) = 0 := by
  dsimp [shifted2Cost, horizon2Cost, clfResidual]
  rw [Int.mul_add, Int.mul_add, Int.mul_sub, Int.mul_add]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have t1 : g * (g * lTerm) = g * g * lTerm := (Int.mul_assoc g g lTerm).symm
  have t2 : g * (g * g * vfNext) = g * g * (g * vfNext) := by ac_rfl
  rw [t1, t2]
  have ha : g * l1 + g * g * lTerm + g * g * (g * vfNext) +
      (-l0 + -(g * l1) + -(g * g * vf) + l0 +
       (-(g * g * lTerm) + -(g * g * (g * vfNext)) + g * g * vf)) =
      (l0 + -l0) + (g * l1 + -(g * l1)) + (g * g * lTerm + -(g * g * lTerm)) +
        (g * g * (g * vfNext) + -(g * g * (g * vfNext))) + (g * g * vf + -(g * g * vf)) := by
    ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg]
  rfl

theorem shifted2_cost_decrease_of_clf (g l0 l1 lTerm vf vfNext : Int)
    (hclf : clfResidual lTerm g vfNext vf <= 0) :
    g * shifted2Cost l1 lTerm vfNext g <= horizon2Cost g l0 l1 vf - l0 := by
  have hid := shifted2_exact_identity g l0 l1 lTerm vf vfNext
  have hg2 : 0 <= g * g := by
    if hg : 0 <= g then exact Int.mul_nonneg hg hg else
      have hsub : 0 <= 0 - g := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge hg))
      have hneg : 0 <= -g := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg g g]
      exact Int.mul_nonneg hneg hneg
  have hterm : g * g * clfResidual lTerm g vfNext vf <= 0 := by
    have hnn : 0 <= -(clfResidual lTerm g vfNext vf) := by
      simpa [Int.zero_sub] using (Int.sub_nonneg.mpr hclf)
    have hp : 0 <= -(g * g * clfResidual lTerm g vfNext vf) := by
      rw [← Int.mul_neg]
      exact Int.mul_nonneg hg2 hnn
    have hs := Int.add_le_add_left hp (g * g * clfResidual lTerm g vfNext vf)
    rwa [Int.add_right_neg, Int.add_zero] at hs
  have hsum := Int.add_le_add_left hterm (horizon2Cost g l0 l1 vf - l0)
  rw [Int.add_zero] at hsum
  have heq : g * shifted2Cost l1 lTerm vfNext g =
      horizon2Cost g l0 l1 vf - l0 + g * g * clfResidual lTerm g vfNext vf :=
    Int.sub_eq_zero.mp hid
  rwa [← heq] at hsum

theorem clfResidual_zero_at_eq (g vf : Int) :
    clfResidual 0 g vf vf = g * vf - vf := by
  dsimp [clfResidual]
  rw [Int.zero_add]

theorem clfResidual_zero_at_origin :
    clfResidual 0 1 0 0 = 0 := rfl

theorem horizon2Cost_nonneg (g l0 l1 vf : Int)
    (hg : 0 <= g) (h0 : 0 <= l0) (h1 : 0 <= l1) (hvf : 0 <= vf) :
    0 <= horizon2Cost g l0 l1 vf := by
  dsimp [horizon2Cost]
  exact Int.add_nonneg (Int.add_nonneg h0 (Int.mul_nonneg hg h1)) (Int.mul_nonneg (Int.mul_nonneg hg hg) hvf)

theorem horizon2Cost_zero_discount (l0 l1 vf : Int) :
    horizon2Cost 0 l0 l1 vf = l0 := by
  dsimp [horizon2Cost]
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero]

theorem horizon2Cost_monotone_stage0 (g a0 b0 l1 vf : Int) (h : a0 <= b0) :
    horizon2Cost g a0 l1 vf <= horizon2Cost g b0 l1 vf := by
  dsimp [horizon2Cost]
  exact Int.add_le_add_right (Int.add_le_add_right h (g * l1)) (g * g * vf)

theorem horizon2Cost_monotone_stage1 (g l0 a1 b1 vf : Int) (hg : 0 <= g) (h : a1 <= b1) :
    horizon2Cost g l0 a1 vf <= horizon2Cost g l0 b1 vf := by
  dsimp [horizon2Cost]
  exact Int.add_le_add_right (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h hg) l0) (g * g * vf)

theorem horizon2Cost_monotone_terminal (g l0 l1 vf1 vf2 : Int) (h : vf1 <= vf2) :
    horizon2Cost g l0 l1 vf1 <= horizon2Cost g l0 l1 vf2 := by
  dsimp [horizon2Cost]
  have hg2 : 0 <= g * g := by
    if hg : 0 <= g then exact Int.mul_nonneg hg hg else
      have hsub : 0 <= 0 - g := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge hg))
      have hneg : 0 <= -g := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg g g]
      exact Int.mul_nonneg hneg hneg
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h hg2) (l0 + g * l1)

theorem bellmanStep_monotone_stage (l1 l2 g jNext : Int) (hl : l1 <= l2) :
    bellmanStep l1 g jNext <= bellmanStep l2 g jNext :=
  Int.add_le_add_right hl (g * jNext)

theorem bellmanStep_monotone_value (l g j1 j2 : Int) (hg : 0 <= g) (hj : j1 <= j2) :
    bellmanStep l g j1 <= bellmanStep l g j2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hj hg) l

theorem bellmanStep_zero_eq (g : Int) : bellmanStep 0 g 0 = 0 := by
  dsimp [bellmanStep]
  rw [Int.mul_zero, Int.add_zero]

theorem bellmanStep_fixed_point_gap (l g j : Int) (hfix : j = bellmanStep l g j) :
    j - g * j = l := by
  dsimp [bellmanStep] at hfix
  have h1 : j - g * j = (l + g * j) - g * j := congrFun (congrArg HSub.hSub hfix) (g * j)
  rw [h1, Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem terminal_upper_bound_shift (vf jx jxf c : Int) (h : jx - jxf <= c) (hc : c <= vf) :
    jx - jxf <= vf :=
  Int.le_trans h hc

theorem terminal_value_diff_self (jf : Int) : jf - jf = 0 :=
  Int.sub_self jf

theorem lyapunov_drop_pos (v0 v1 l0 : Int) (hle : v1 <= v0 - l0) (hl : 0 < l0) :
    v1 < v0 := by
  have hs : v0 - l0 < v0 := by
    have hd : v0 - (v0 - l0) = l0 := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      have ha : v0 + (-v0 + l0) = (v0 + -v0) + l0 := by ac_rfl
      rw [ha, Int.add_right_neg, Int.zero_add]
    exact Int.sub_pos.mp (by rwa [hd])
  exact Int.lt_of_le_of_lt hle hs

theorem undiscounted_horizon2_sum (l0 l1 vf : Int) :
    horizon2Cost 1 l0 l1 vf = l0 + l1 + vf := by
  dsimp [horizon2Cost]
  simp only [Int.one_mul]

theorem undiscounted_shifted2_sum (l1 lTerm vfNext : Int) :
    shifted2Cost l1 lTerm vfNext 1 = l1 + lTerm + vfNext := by
  dsimp [shifted2Cost]
  simp only [Int.one_mul]

theorem discount_sq_monotone (g1 g2 : Int) (h1 : 0 <= g1) (hle : g1 <= g2) :
    g1 * g1 <= g2 * g2 :=
  Int.mul_le_mul hle hle h1 (Int.le_trans h1 hle)

theorem bellman_contraction_margin (g d : Int) (hg : 0 <= g) (hd : 0 <= d) :
    0 <= g * d :=
  Int.mul_nonneg hg hd

end PolicyGuidedMpcLyapunov
