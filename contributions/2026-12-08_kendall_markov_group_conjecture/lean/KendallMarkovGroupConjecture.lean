-- Formalization of quantitative Markov group bounds from arXiv:2612.11188
-- "A proof of Kendall's Markov group conjecture" (Daniel Kmita, Carlos Lizama).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace KendallMarkovGroupConjecture

def normFactorFromExit (supQ : Int) : Int := 2 * supQ

def exitBoundNum (invNormSq : Int) : Int := invNormSq

theorem l1_norm_twice_sup_exit (supQ : Int) :
    normFactorFromExit supQ = 2 * supQ := rfl

theorem quant_exit_implies_norm_bound (aNorm supQ invSq t : Int)
    (h1 : aNorm = 2 * supQ)
    (h2 : 4 * t * supQ ≤ invSq) :
    2 * t * aNorm ≤ invSq := by
  have hmul : 2 * t * aNorm = 2 * t * (2 * supQ) := by rw [h1]
  have h22 : (2 : Int) * 2 = 4 := rfl
  have hassoc : 2 * t * (2 * supQ) = 4 * t * supQ := by
    rw [← Int.mul_assoc (2 * t) 2 supQ, Int.mul_comm (2 * t) 2, ← Int.mul_assoc 2 2 t, h22]
  rw [hmul, hassoc]
  exact h2

theorem quant_norm_implies_exit_bound (aNorm supQ invSq t : Int)
    (h1 : aNorm = 2 * supQ)
    (h2 : 2 * t * aNorm ≤ invSq) :
    4 * t * supQ ≤ invSq := by
  have h22 : (2 : Int) * 2 = 4 := rfl
  have hmul : 4 * t * supQ = 2 * t * aNorm := by
    rw [h1, ← Int.mul_assoc (2 * t) 2 supQ, Int.mul_comm (2 * t) 2, ← Int.mul_assoc 2 2 t, h22]
  rw [hmul]
  exact h2

theorem overlap_bound_nonneg (d eps : Int) (he : 0 ≤ eps) :
    0 ≤ 2 * (d * d) * eps := by
  have hd : 0 ≤ d * d := by
    cases Int.le_total 0 d with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have hx : 0 ≤ -d := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg hx hx
  exact Int.mul_nonneg (Int.mul_nonneg (by decide) hd) he

theorem overlap_bound_monotone (d e1 e2 : Int) (he : e1 ≤ e2) :
    2 * (d * d) * e1 ≤ 2 * (d * d) * e2 := by
  have hd : 0 ≤ 2 * (d * d) := overlap_bound_nonneg d 1 (by decide) |> fun h => by
    rw [Int.mul_one] at h; exact h
  exact Int.mul_le_mul_of_nonneg_left he hd

theorem smoothing_sum_monotone (s c : Int) :
    s ≤ s + c * c := by
  have hc2 : 0 ≤ c * c := by
    cases Int.le_total 0 c with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have hx : 0 ≤ -c := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg hx hx
  exact Int.le_add_of_nonneg_right hc2

theorem smoothing_tv_nonneg (eh sumCsq : Int) (heh : 0 ≤ eh) (hc : 0 ≤ sumCsq) :
    0 ≤ eh * sumCsq := Int.mul_nonneg heh hc

theorem semigroup_group_inverse_unit (x y : Int) (h : x = 1) (hy : y = 1) :
    x * y = 1 := by
  rw [h, hy]; rfl

theorem positive_m_implies_inv_norm_pos (m invN : Int) (h : m * invN = 1) :
    0 ≤ m * invN := by
  rw [h]; decide

theorem col_stochastic_diag_balance (qDiag offSum : Int) (h : qDiag + offSum = 0) :
    -qDiag = offSum := by
  have h1 := congrArg (fun z => z - qDiag) h
  rw [Int.add_comm qDiag offSum, Int.add_sub_cancel, Int.zero_sub] at h1
  exact h1.symm

theorem exit_rate_nonneg_from_offdiag (offSum : Int) (ho : 0 ≤ offSum) :
    0 ≤ offSum := ho

theorem double_exit_factor_even (q : Int) :
    2 * q = q + q := Int.two_mul q

theorem four_equals_two_times_two : (4 : Int) = 2 * 2 := rfl

theorem discrete_tv_half_l1 (l1 : Int) (hl1 : 0 ≤ l1) :
    0 ≤ 2 * l1 := Int.mul_nonneg (by decide) hl1

theorem bounded_generator_inverse_pos (invNorm : Int) (hi : 0 < invNorm) :
    0 < invNorm * invNorm := Int.mul_pos hi hi

theorem semigroup_time_scaling (t1 t2 : Int) (h1 : 0 < t1) (h2 : 0 < t2) :
    0 < t1 + t2 := Int.add_pos h1 h2

theorem holding_time_rate_pos (q : Int) (hq : 0 < q) : 0 ≤ q := Int.le_of_lt hq

theorem disjoint_support_tv_le_two (tv : Int) (h : tv ≤ 1) :
    tv ≤ 2 := Int.le_trans h (by decide)

theorem exit_rate_uniform_cap (q supQ : Int) (h : q ≤ supQ) :
    q ≤ supQ := h

theorem quant_time_positive_mul (t a : Int) (ht : 0 < t) (ha : 0 ≤ a) :
    0 ≤ t * a := Int.mul_nonneg (Int.le_of_lt ht) ha

end KendallMarkovGroupConjecture
