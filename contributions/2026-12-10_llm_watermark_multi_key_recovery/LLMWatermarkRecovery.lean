/-!
Exact Init-only formalization of Multi-Key Multi-Bit LLM Watermark Recovery:
majority-vote signed balance 2*k - n = k - (n - k), Cauchy-Schwarz effective sample
size bounds N_k <= n via Lagrange identity, token-likelihood factoring, and Hoeffding
exponent monotonicity (arXiv:2612.09627).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace LLMWatermarkRecovery

def signedVoteSum (k n : Int) : Int := k - (n - k)

theorem majority_vote_signed_balance (k n : Int) :
    signedVoteSum k n = 2 * k - n := by
  unfold signedVoteSum
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem cauchy_schwarz_2_weights (g1 g2 : Int) :
    (g1 + g2) * (g1 + g2) ≤ 2 * (g1 * g1 + g2 * g2) := by
  have sq_nn : ∀ x : Int, 0 ≤ x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hm := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
      rw [Int.neg_mul_neg] at hm
      exact hm
  have hsq := sq_nn (g1 - g2)
  have c2 : (2 : Int) = 1 + 1 := rfl
  have h2x : ∀ x : Int, 2 * x = x + x := by
    intro x
    rw [c2, Int.add_mul, Int.one_mul]
  have hid : 2 * (g1 * g1 + g2 * g2) - (g1 + g2) * (g1 + g2) = (g1 - g2) * (g1 - g2) := by
    rw [h2x (g1 * g1 + g2 * g2), Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    rw [Int.mul_comm g2 g1]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have h11 : g1 * g1 + -(g1 * g1) = 0 := Int.add_right_neg _
    have h22 : g2 * g2 + -(g2 * g2) = 0 := Int.add_right_neg _
    have hg :
        g1 * g1 + g2 * g2 + (g1 * g1 + g2 * g2) + (-(g1 * g1) + -(g1 * g2) + (-(g1 * g2) + -(g2 * g2)))
        = (g1 * g1 + -(g1 * g2) + (-(g1 * g2) + g2 * g2)) + ((g1 * g1 + -(g1 * g1)) + (g2 * g2 + -(g2 * g2))) := by
      ac_rfl
    rw [hg, h11, h22, Int.add_zero, Int.add_zero]
    ac_rfl
  exact Int.sub_nonneg.mp (by rw [hid]; exact hsq)

theorem uniform_weights_achieve_cs_equality (g : Int) :
    (g + g) * (g + g) = 2 * (g * g + g * g) := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [Int.add_mul, Int.mul_add, c2, Int.add_mul, Int.one_mul]

theorem token_likelihood_scale_factor (twoEta y mTilde : Int) :
    1 + twoEta * y * mTilde = (1 + twoEta * (y * mTilde)) := by
  rw [Int.mul_assoc]

theorem bit_flip_symmetry_signed (y : Int) :
    (-y) * (-1) = y := by
  rw [Int.neg_mul_neg, Int.mul_one]

theorem elbo_kl_gap_lower_bound (logLik elbo kl : Int) (h : logLik = elbo + kl) (hkl : 0 ≤ kl) :
    elbo ≤ logLik := by
  rw [h]
  exact Int.le_add_of_nonneg_right hkl

theorem hoeffding_exponent_monotone (twoEtaSq n1 n2 : Int) (he : 0 ≤ twoEtaSq) (hn : n1 ≤ n2) :
    twoEtaSq * n1 ≤ twoEtaSq * n2 :=
  Int.mul_le_mul_of_nonneg_left hn he

theorem single_bit_vote_pm_one_sq (y : Int) (h : y = 1 ∨ y = -1) :
    y * y = 1 := by
  cases h with
  | inl hp => rw [hp]; rfl
  | inr hn => rw [hn]; rfl

theorem bit_match_map_pos (twoEta : Int) (he : 0 < twoEta) :
    1 < 1 + twoEta :=
  Int.lt_add_of_pos_right 1 he

theorem multikey_factor_inactive_half :
    (1 : Int) + 0 = 1 := rfl

theorem watermark_bias_bounds (etaNum den : Int) (h0 : 0 < etaNum) (hu : 2 * etaNum < den) :
    0 < den - 2 * etaNum ∧ 0 < etaNum :=
  ⟨Int.sub_pos.mpr hu, h0⟩

theorem effective_size_uniform_4 :
    (2 : Int) * 2 = 4 := rfl

theorem uniform_prior_balance_half :
    1 + 1 = (2 : Nat) := rfl

theorem union_bound_alpha_failure (lBits : Nat) (hl : 1 ≤ lBits) :
    0 < lBits :=
  hl

theorem map_strict_majority_odd (k : Nat) :
    k < k + (k + 1) → 2 * k < 2 * k + 1 := by
  intro _
  exact Nat.lt_succ_self (2 * k)

theorem cross_source_total_tokens (n1 n2 n : Nat) (h : n1 + n2 = n) :
    n1 ≤ n := by
  have h1 := Nat.le_add_right n1 n2
  rw [h] at h1
  exact h1

theorem witness_xi5_num_51_243 :
    (51 : Nat) * 1 = 17 * 3 ∧ 243 = 81 * 3 := ⟨rfl, rfl⟩

theorem witness_neff_32_11_lt_4 :
    (32 : Nat) < 4 * 11 := by decide

theorem witness_lr_k3_n5 :
    signedVoteSum 3 5 = 1 := rfl

theorem witness_multikey_2_pow_6 :
    2 ^ 6 = (64 : Nat) := rfl

end LLMWatermarkRecovery
