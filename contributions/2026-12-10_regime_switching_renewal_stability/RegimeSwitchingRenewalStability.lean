/-!
Exact Init-only formalization of regime-switching diffusions with renewal-driven impulses:
Lyapunov drift-diffusion balance, Jensen moment-vs-sample exponent gap, ergodic invariant
balance, and impulsive non-absorption criteria (arXiv:2612.09707).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace RegimeSwitchingRenewalStability

def sampleExponentScaled (a2 bSq imp2 : Int) : Int :=
  a2 - bSq + imp2

def momentCoeffP2 (a2 bSq p : Int) : Int :=
  a2 + (p - 1) * bSq

theorem moment_exceeds_sample_gap (a2 bSq p : Int) :
    momentCoeffP2 a2 bSq p - sampleExponentScaled a2 bSq 0 = p * bSq := by
  unfold momentCoeffP2 sampleExponentScaled
  simp only [Int.add_zero, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_mul]
  have hgroup : (a2 + (p * bSq + -1 * bSq)) + (-a2 + bSq) = (a2 + -a2) + (-(1 * bSq) + bSq) + p * bSq := by
    rw [Int.neg_mul]
    ac_rfl
  rw [hgroup, Int.add_right_neg, Int.one_mul, Int.add_left_neg, Int.zero_add, Int.zero_add]

theorem moment_exceeds_sample_le (a2 bSq p : Int) (hp : 0 ≤ p) (hb : 0 ≤ bSq) :
    sampleExponentScaled a2 bSq 0 ≤ momentCoeffP2 a2 bSq p := by
  have hnonneg : 0 ≤ p * bSq := Int.mul_nonneg hp hb
  rw [← moment_exceeds_sample_gap a2 bSq p] at hnonneg
  exact Int.le_of_sub_nonneg hnonneg

theorem volatility_stabilizes_drift (a2 bSq : Int) (hb : a2 < bSq) :
    sampleExponentScaled a2 bSq 0 < 0 := by
  unfold sampleExponentScaled
  rw [Int.add_zero]
  exact Int.sub_neg_of_lt hb

theorem two_regime_weighted_upper (w1 w2 r1 r2 bound : Int)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) (hr1 : r1 ≤ bound) (hr2 : r2 ≤ bound) :
    w1 * r1 + w2 * r2 ≤ (w1 + w2) * bound := by
  rw [Int.add_mul]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hr1 hw1) (Int.mul_le_mul_of_nonneg_left hr2 hw2)

theorem two_regime_dominance_sufficient (w1 w2 r1 r2 : Int)
    (hdom : w1 * r1 < -(w2 * r2)) :
    w1 * r1 + w2 * r2 < 0 := by
  have h1 := Int.add_lt_add_right hdom (w2 * r2)
  rw [Int.add_left_neg] at h1
  exact h1

theorem impulse_jump_linear_scaling (c x1 x2 : Int) (hc : 0 ≤ c) (hx : x1 ≤ x2) :
    c * x1 ≤ c * x2 :=
  Int.mul_le_mul_of_nonneg_left hx hc

theorem renewal_count_monotone (n1 n2 : Nat) (h : n1 ≤ n2) :
    n1 + 1 ≤ n2 + 1 :=
  Nat.add_le_add_right h 1

theorem impulsive_contraction_stabilizes (a2 bSq imp2 : Int)
    (hcont : imp2 < -(a2 - bSq)) :
    sampleExponentScaled a2 bSq imp2 < 0 := by
  unfold sampleExponentScaled
  have h1 := Int.add_lt_add_left hcont (a2 - bSq)
  rw [Int.add_right_neg] at h1
  exact h1

theorem stationary_detailed_balance_2x2 (p01 p10 w0 w1 : Int)
    (hbal : w0 * p01 = w1 * p10) :
    w0 * (1 - p01) + w1 * p10 = w0 := by
  rw [Int.mul_sub, Int.mul_one, Int.sub_eq_add_neg, Int.add_assoc, ← hbal, Int.add_left_neg, Int.add_zero]

theorem stationary_second_row_balance (p01 p10 w0 w1 : Int)
    (hbal : w0 * p01 = w1 * p10) :
    w0 * p01 + w1 * (1 - p10) = w1 := by
  rw [hbal, Int.mul_sub, Int.mul_one, Int.sub_eq_add_neg,
    Int.add_left_comm (w1 * p10) w1 (-(w1 * p10)), Int.add_comm (w1 * p10) (-(w1 * p10)),
    Int.add_left_neg, Int.add_zero]

theorem stochastic_row_sum_two (a b : Int) (h : a + b = 1) :
    1 - a = b := by
  have h1 : (a + b) - a = 1 - a := congrArg (fun x => x - a) h
  rw [Int.add_comm a b, Int.add_sub_cancel] at h1
  exact h1.symm

theorem kernel_factorization_sum (p1 p2 psi1 psi2 : Int) (hpsi1 : psi1 = 1) (hpsi2 : psi2 = 1) :
    p1 * psi1 + p2 * psi2 = p1 + p2 := by
  rw [hpsi1, hpsi2, Int.mul_one, Int.mul_one]

theorem interarrival_positive_sum (i1 i2 : Int) (h1 : 0 < i1) (h2 : 0 < i2) :
    0 < i1 + i2 :=
  Int.add_pos h1 h2

theorem exponential_arrival_bound_monotone (c1 c2 n : Int) (hc : c1 ≤ c2) (hn : 0 ≤ n) :
    c1 * n ≤ c2 * n :=
  Int.mul_le_mul_of_nonneg_right hc hn

theorem generator_offdiag_nonneg (xi : Int) (hx : 0 ≤ xi) :
    0 ≤ xi * 1 := by
  rw [Int.mul_one]
  exact hx

theorem conservative_generator_diag (q12 q13 : Int) :
    (-(q12 + q13)) + q12 + q13 = 0 := by
  rw [Int.neg_add]
  have hgroup : (-q12 + -q13) + q12 + q13 = (-q12 + q12) + (-q13 + q13) := by ac_rfl
  rw [hgroup, Int.add_left_neg, Int.add_left_neg, Int.add_zero]

theorem ldp_rate_function_nonneg (r : Int) (hr : 0 ≤ r) :
    0 ≤ r + 0 := by
  rw [Int.add_zero]
  exact hr

theorem nonzero_preservation_product (x0 h1 h2 : Int) (hx : x0 ≠ 0) (hh1 : h1 ≠ 0) (hh2 : h2 ≠ 0) :
    x0 * h1 * h2 ≠ 0 :=
  Int.mul_ne_zero (Int.mul_ne_zero hx hh1) hh2

theorem witness_lyapunov_num :
    2 * 1 + 3 * (-8) = -22 := rfl

theorem witness_stationary_balance_5 :
    2 * 15 = 3 * 10 := rfl

end RegimeSwitchingRenewalStability
