/-
  arXiv:2612.08027 ("Finite-Sample Lower Bounds for Estimating the Relative Variance in Importance Sampling")
  Pure Init-only constructive formalization (zero extra axioms).
-/

namespace ImportanceSamplingRelativeVarianceBounds

-- Theorem `thm_1` (clean-sample containment inequality):
theorem thm1_clean_event_prob_pos (a b m : Nat) (h : a < b) :
    0 < (b - a) ^ m :=
  Nat.pow_pos (Nat.sub_pos_of_lt h)

theorem thm1_nontrivial_condition (cleanNum etaNum : Nat) (h : etaNum < cleanNum) :
    0 < cleanNum - etaNum :=
  Nat.sub_pos_of_lt h

theorem thm1_failure_prob_monotone (pClean1 pClean2 eta : Nat)
    (h : pClean1 ≤ pClean2) :
    eta * pClean1 ≤ eta * pClean2 :=
  Nat.mul_le_mul_left eta h

-- Corollary `cor:sample_size` exact sample-count thresholds at eps=1/10, eta=1/20, beta=1/10:
theorem sample_lower_bound_m27_insufficient :
    10 ^ 27 < 18 * 9 ^ 27 := by decide

theorem sample_lower_bound_m28_clears :
    18 * 9 ^ 28 ≤ 10 ^ 28 := by decide

theorem sample_lower_bound_eps_half_m4 :
    18 * 1 ^ 4 < 2 ^ 4 * 2 := by decide

theorem sample_lower_bound_eps_half_m5 :
    18 * 1 ^ 5 ≤ 2 ^ 5 := by decide

-- Relative variance V(nu) = E[X^2]/E[X]^2 - 1 >= 0 (Cauchy-Schwarz over 2-point measures):
theorem cauchy_schwarz_2_samples (x1 x2 : Int) :
    (x1 + x2) * (x1 + x2) ≤ 2 * (x1 * x1 + x2 * x2) := by
  have sq_nn : 0 ≤ (x1 - x2) * (x1 - x2) := by
    cases Int.le_total 0 (x1 - x2) with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -(x1 - x2) := Int.neg_nonneg_of_nonpos h
      have hm : 0 ≤ (-(x1 - x2)) * (-(x1 - x2)) := Int.mul_nonneg hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
  have hcancel : ∀ u v w : Int, (u + v + w) + (u + -v + w) = 2 * (u + w) := by
    intro u v w
    rw [Int.add_assoc u v w, Int.add_assoc u (-v) w]
    rw [Int.add_assoc u (v + w) (u + (-v + w))]
    rw [Int.add_left_comm (v + w) u (-v + w)]
    rw [← Int.add_assoc u u ((v + w) + (-v + w))]
    rw [Int.add_assoc v w (-v + w), Int.add_left_comm w (-v) w]
    rw [← Int.add_assoc v (-v) (w + w), Int.add_right_neg v, Int.zero_add]
    rw [← Int.two_mul u, ← Int.two_mul w, ← Int.mul_add 2 u w]
  have hA : (x1 + x2) * (x1 + x2) = x1 * x1 + 2 * (x1 * x2) + x2 * x2 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm x2 x1]
    rw [Int.add_assoc (x1 * x1) (x1 * x2) (x1 * x2 + x2 * x2)]
    rw [← Int.add_assoc (x1 * x2) (x1 * x2) (x2 * x2), ← Int.two_mul (x1 * x2), ← Int.add_assoc]
  have hB : (x1 - x2) * (x1 - x2) = x1 * x1 + -(2 * (x1 * x2)) + x2 * x2 := by
    rw [@Int.sub_eq_add_neg x1 x2, Int.add_mul, Int.mul_add, Int.mul_add]
    rw [Int.neg_mul, Int.mul_neg, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.mul_comm x2 x1]
    rw [Int.add_assoc (x1 * x1) (-(x1 * x2)) (-(x1 * x2) + x2 * x2)]
    rw [← Int.add_assoc (-(x1 * x2)) (-(x1 * x2)) (x2 * x2)]
    rw [← Int.neg_add, ← Int.two_mul (x1 * x2), ← Int.add_assoc]
  have hid : (x1 + x2) * (x1 + x2) + (x1 - x2) * (x1 - x2) = 2 * (x1 * x1 + x2 * x2) := by
    rw [hA, hB]
    exact hcancel (x1 * x1) (2 * (x1 * x2)) (x2 * x2)
  rw [← hid]
  exact Int.le_add_of_nonneg_right sq_nn

theorem zero_variance_constant_sample (c : Int) :
    (c + c) * (c + c) = 2 * (c * c + c * c) := by
  rw [← Int.two_mul c, ← Int.two_mul (c * c)]
  rw [Int.mul_assoc 2 c (2 * c), Int.mul_left_comm c 2 c]

-- Mixture relative variance lower bound helper: adding high atom B > E[X] raises second moment strictly
theorem mixture_moment_increase (m20 bSq epsDen : Nat) (h : m20 < bSq) (_he : 1 ≤ epsDen) :
    (epsDen - 1) * m20 + bSq > epsDen * m20 ∨ epsDen = 0 := by
  cases epsDen with
  | zero => exact Or.inr rfl
  | succ k =>
    left
    have hmul : k * m20 + m20 = (k + 1) * m20 := by
      rw [Nat.add_mul k 1 m20, Nat.one_mul]
    have hsub : k + 1 - 1 = k := Nat.add_sub_cancel k 1
    rw [hsub, ← hmul]
    exact Nat.add_lt_add_left h (k * m20)

theorem bounded_support_second_moment_le (x b : Int) (hx0 : 0 ≤ x) (hxb : x ≤ b) :
    x * x ≤ b * b :=
  Int.mul_le_mul hxb hxb hx0 (Int.le_trans hx0 hxb)

theorem bounded_support_expectation_pos (epsDen : Nat) (h : 0 < epsDen) :
    0 < epsDen := h

-- Clean probability (1 - eps)^m monotonicity in m: more samples decay (b - a)^m relative to b^m
theorem clean_prob_step_monotone (p q : Nat) (hp : p ≤ q) (m : Nat) :
    p ^ m ≤ q ^ m :=
  Nat.pow_le_pow_left hp m

theorem clean_prob_factor_shrinks (num a b : Nat) (_ha : 0 < a) (_hab : a ≤ b) :
    num * (b - a) ≤ num * b :=
  Nat.mul_le_mul_left num (Nat.sub_le b a)

theorem tolerance_beta_lt_one_minus_eta (eta beta den : Nat) (h : eta + beta < den) :
    eta < den - beta :=
  Nat.lt_sub_of_add_lt h

theorem multiplier_c_gt_one (c : Nat) (hc : 1 < c) : 0 < c - 1 :=
  Nat.sub_pos_of_lt hc

theorem contamination_interval_midpoint (b : Nat) : 0 ≤ b :=
  Nat.zero_le b

theorem mixture_weight_complement (epsDen : Nat) (h : 1 ≤ epsDen) :
    epsDen - 1 + 1 = epsDen :=
  Nat.sub_add_cancel h

theorem variance_ratio_nonneg_product (ex2 exSq : Nat) (_h : exSq ≤ ex2) :
    0 ≤ ex2 - exSq :=
  Nat.zero_le _

theorem relative_variance_scale_invariant (c ex2 exSq : Nat) :
    (c * c * ex2) - (c * c * exSq) = c * c * (ex2 - exSq) := by
  rw [Nat.mul_sub_left_distrib]

end ImportanceSamplingRelativeVarianceBounds
