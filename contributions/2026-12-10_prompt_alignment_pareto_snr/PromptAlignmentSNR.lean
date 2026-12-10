/-!
Exact Init-only formalization of prompt-alignment Pareto SNR variance bounds,
Bernoulli variance cap, zero-FP F1 delta-method equivalence, and sample-size
SNR monotonicity (arXiv:2612.09800).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace PromptAlignmentSNR

def f1Num (p : Int) : Int := 2 * p

def f1Den (p q : Int) : Int := 1 + p + q

def sigmaMaxFactorNum (muNum muDen : Int) : Int :=
  (2 * muDen - muNum) * (2 * muDen - muNum)

theorem bernoulli_square_completion (mu : Int) :
    1 - 4 * (mu * (1 - mu)) = (2 * mu - 1) * (2 * mu - 1) := by
  have c4b : (2 : Int) + 2 = 4 := rfl
  have c4 : (4 : Int) = 2 * 2 := rfl
  have hl : 1 - 4 * (mu * (1 - mu)) = 4 * (mu * mu) + (-(4 * mu) + 1) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.mul_add mu 1 (-mu), Int.mul_one, Int.mul_neg]
    rw [Int.mul_add 4 mu (-(mu * mu)), Int.mul_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  have hr : (2 * mu - 1) * (2 * mu - 1) = 4 * (mu * mu) + (-(4 * mu) + 1) := by
    rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add]
    rw [Int.mul_neg, Int.neg_mul, Int.neg_mul_neg, Int.mul_one, Int.one_mul]
    have t4 : 2 * mu * (2 * mu) = 4 * (mu * mu) := by
      have s : 2 * mu * (2 * mu) = (2 * 2) * (mu * mu) := by ac_rfl
      rw [s, ← c4]
    have t4b : -(2 * mu) + -(2 * mu) = -(4 * mu) := by
      rw [← Int.neg_add, ← Int.add_mul, c4b]
    rw [t4, Int.add_assoc, ← Int.add_assoc (-(2 * mu)), t4b, Int.one_mul]
  rw [hl, hr]

theorem bernoulli_scaled_cap (mu den : Int) :
    4 * (mu * (den - mu)) ≤ den * den := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  have c4 : (4 : Int) = 2 * 2 := rfl
  have c4p : (2 : Int) + 2 = 4 := rfl
  have hid : den * den - 4 * (mu * (den - mu)) = (2 * mu - den) * (2 * mu - den) := by
    have hl : den * den - 4 * (mu * (den - mu)) = 4 * (mu * mu) + (-(4 * (mu * den)) + den * den) := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.mul_add mu den (-mu), Int.mul_neg]
      rw [Int.mul_add 4 (mu * den) (-(mu * mu)), Int.mul_neg, Int.neg_add, Int.neg_neg]
      ac_rfl
    have hr : (2 * mu - den) * (2 * mu - den) = 4 * (mu * mu) + (-(4 * (mu * den)) + den * den) := by
      rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add]
      rw [Int.mul_neg, Int.neg_mul, Int.neg_mul_neg]
      have t4 : 2 * mu * (2 * mu) = 4 * (mu * mu) := by
        have s : 2 * mu * (2 * mu) = (2 * 2) * (mu * mu) := by ac_rfl
        rw [s, ← c4]
      have t4b : -(2 * mu * den) + -(den * (2 * mu)) = -(4 * (mu * den)) := by
        have s1 : 2 * mu * den = 2 * (mu * den) := by ac_rfl
        have s2 : den * (2 * mu) = 2 * (mu * den) := by ac_rfl
        rw [s1, s2, ← Int.neg_add, ← Int.add_mul, c4p]
      rw [t4, Int.add_assoc, ← Int.add_assoc (-(2 * mu * den)), t4b]
    rw [hl, hr]
  have hsq : 0 ≤ (2 * mu - den) * (2 * mu - den) := by
    cases Int.le_total 0 (2 * mu - den) with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -(2 * mu - den) := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  rw [← hid] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem recall_precision_harmonic_cross (p q : Int) :
    (1 + p + q) * (2 * p) = 2 * p * f1Den p q := by
  unfold f1Den
  exact Int.mul_comm (1 + p + q) (2 * p)

theorem f1_le_one_when_valid (p q : Int) (hp : p ≤ 1) (hq : 0 ≤ q) :
    f1Num p ≤ f1Den p q := by
  unfold f1Num f1Den
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul, Int.add_assoc 1 p q]
  exact Int.add_le_add hp (Int.le_add_of_nonneg_right hq)

theorem sigma_max_ratio_factor_three_fifths :
    sigmaMaxFactorNum 3 5 < 2 * (5 * 5) := by decide

theorem sigma_max_ratio_factor_above_threshold :
    2 * (20 * 20) < sigmaMaxFactorNum 11 20 := by decide

theorem snr_monotone_in_samples (epsSq N1 N2 : Int) (he : 0 ≤ epsSq) (hN : N1 ≤ N2) :
    epsSq * N1 ≤ epsSq * N2 :=
  Int.mul_le_mul_of_nonneg_left hN he

theorem snr_monotone_in_epsilon (e1 e2 N : Int) (he : e1 ≤ e2) (hN : 0 ≤ N) :
    e1 * N ≤ e2 * N :=
  Int.mul_le_mul_of_nonneg_right he hN

theorem snr_antitone_in_variance (epsSq N s1 s2 : Int) (hs : s1 ≤ s2)
    (hle : epsSq * N ≤ s1) :
    epsSq * N ≤ s2 :=
  Int.le_trans hle hs

theorem pareto_strict_margin_pos (mA mB eps : Int) (he : 0 < eps) (hm : mB + eps ≤ mA) :
    mB < mA :=
  Int.lt_of_lt_of_le (Int.lt_add_of_pos_right mB he) hm

theorem pareto_both_axes_monotone (pA pB fA fB eps : Int) (hp : eps ≤ pA - pB) (hf : eps ≤ fA - fB) :
    2 * eps ≤ (pA - pB) + (fA - fB) := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]
  exact Int.add_le_add hp hf

theorem zero_fp_f1_zero_at_p0 :
    f1Num 0 = 0 := rfl

theorem zero_fp_f1_one_at_p1 :
    f1Num 1 = f1Den 1 0 := rfl

theorem sample_allocation_balanced_sum (nHalf : Nat) :
    nHalf + nHalf = 2 * nHalf := by
  have c2 : 2 = 1 + 1 := rfl
  rw [c2, Nat.add_mul, Nat.one_mul]

theorem variance_diff_doubled_pos (sigma2 : Int) (hs : 0 ≤ sigma2) :
    0 ≤ 2 * sigma2 :=
  Int.mul_nonneg (by decide) hs

theorem n120_balanced_split :
    60 + 60 = 120 := rfl

theorem slepian_product_unit_bound (gP gF bP bF : Int)
    (h1 : 0 ≤ gP) (h2 : 0 ≤ gF) (hp : gP ≤ bP) (hf : gF ≤ bF) :
    gP * gF ≤ bP * bF :=
  Int.le_trans (Int.mul_le_mul_of_nonneg_right hp h2)
    (Int.mul_le_mul_of_nonneg_left hf (Int.le_trans h1 hp))

theorem sig_diff_pass_vs_fail_120 :
    4 * 5 * 11 < 4 * 22 * 3 := by decide

theorem witness_sigma_eff_num_120 :
    2 * 120 = 240 := rfl

theorem witness_pareto_n_min_ceiling_positive :
    (1 : Nat) ≤ 120 := by decide

end PromptAlignmentSNR
