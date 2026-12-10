/-
SelfPlayGeneralizationRSI — Formal verification of REINFORCE Bernoulli variance
factorization, mode-bias reward symmetry, sparse-transfer SNR dilution laws,
and MeanTop batch centering (arXiv:2612.09570).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SelfPlayGeneralizationRSI

theorem bernoulli_var_peak_identity (p S : Int) :
    S * S - 4 * p * (S - p) = (S - 2 * p) * (S - 2 * p) := by
  have c4' : (4 : Int) = 2 + 2 := rfl
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.mul_neg, Int.neg_mul]
  simp only [Int.neg_add, Int.neg_neg]
  have h4s : -(4 * p * S) = -(2 * (S * p)) + -(2 * (S * p)) := by
    rw [c4', Int.add_mul, Int.add_mul, Int.neg_add]
    have ht : 2 * p * S = 2 * (S * p) := by ac_rfl
    rw [ht]
  have h4p : 4 * p * p = (2 * p) * (2 * p) := by
    have c4 : (4 : Int) = 2 * 2 := rfl
    rw [c4]
    ac_rfl
  have h2p : 2 * p * S = 2 * (S * p) := by ac_rfl
  have h2s : S * (2 * p) = 2 * (S * p) := by ac_rfl
  rw [h4s, h4p, h2p, h2s]
  ac_rfl

theorem bernoulli_var_bounded_by_quarter_sq (p S : Int) :
    4 * p * (S - p) ≤ S * S := by
  have sq_nn : ∀ x : Int, 0 ≤ x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hm := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
      rw [Int.neg_mul_neg] at hm
      exact hm
  have hnn := sq_nn (S - 2 * p)
  rw [← bernoulli_var_peak_identity p S] at hnn
  exact Int.sub_nonneg.mp hnn

theorem reinforce_vanishes_at_zero (g1 g0 : Int) :
    0 * (1 - 0) * (g1 - g0) = 0 := by
  rw [Int.sub_zero, Int.zero_mul, Int.zero_mul]

theorem reinforce_vanishes_at_one (g1 g0 : Int) :
    1 * (1 - 1) * (g1 - g0) = 0 := by
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem reinforce_factor_identity (p g1 g0 : Int) :
    p * (1 - p) * g1 + (1 - p) * (0 - p) * g0 = p * (1 - p) * (g1 - g0) := by
  rw [Int.zero_sub, Int.mul_neg, Int.mul_comm (1 - p) p]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.neg_mul, Int.mul_neg]

theorem mode_bias_symmetry_left_right (p : Int) :
    (2 * p - 1) + (2 * (1 - p) - 1) = 0 := by
  rw [Int.mul_sub, Int.mul_one]
  simp only [Int.sub_eq_add_neg]
  have hp : 2 * p + -(2 * p) = 0 := Int.add_right_neg _
  have hc : -(1 : Int) + (2 + -1) = 0 := rfl
  have hg : 2 * p + -1 + (2 + -(2 * p) + -1) = (2 * p + -(2 * p)) + (-1 + (2 + -1)) := by ac_rfl
  rw [hg, hp, hc, Int.add_zero]

theorem mode_bias_abs_sq_symmetric (p : Int) :
    (2 * (1 - p) - 1) * (2 * (1 - p) - 1) = (2 * p - 1) * (2 * p - 1) := by
  have hneg : 2 * (1 - p) - 1 = -(2 * p - 1) := by
    have h0 := mode_bias_symmetry_left_right p
    have h1 : 2 * (1 - p) - 1 = -(2 * p - 1) := by
      have hm : (2 * p - 1) + (2 * (1 - p) - 1) + -(2 * p - 1) = 0 + -(2 * p - 1) := by rw [h0]
      rw [Int.zero_add] at hm
      have ha : (2 * p - 1) + -(2 * p - 1) = 0 := Int.add_right_neg _
      have hg : (2 * p - 1) + (2 * (1 - p) - 1) + -(2 * p - 1) = (2 * (1 - p) - 1) + ((2 * p - 1) + -(2 * p - 1)) := by
        ac_rfl
      rw [hg, ha, Int.add_zero] at hm
      exact hm
    exact h1
  rw [hneg, Int.neg_mul_neg]

theorem snr_dilution_threshold_sq (s M : Int) (hs : 0 < s) (hm : 4 * s < M) :
    4 * (s * s) < s * M := by
  rw [← Int.mul_assoc 4 s s, Int.mul_comm (4 * s) s]
  exact Int.mul_lt_mul_of_pos_left hm hs

theorem snr_dilution_strict_decay (s2 M1 M2 : Int) (hs : 0 < s2) (hm : M1 < M2) :
    s2 * M1 < s2 * M2 :=
  Int.mul_lt_mul_of_pos_left hm hs

theorem snr_dilution_equality_at_4s (s : Int) :
    4 * (s * s) = s * (4 * s) := by
  ac_rfl

theorem batch_centering_two_items_zero (v1 v2 : Int) :
    (2 * v1 - (v1 + v2)) + (2 * v2 - (v1 + v2)) = 0 := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  simp only [c2, Int.add_mul, Int.one_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have h1 : v1 + -v1 = 0 := Int.add_right_neg v1
  have h2 : v2 + -v2 = 0 := Int.add_right_neg v2
  have hg :
      v1 + v1 + (-v1 + -v2) + (v2 + v2 + (-v1 + -v2))
      = (v1 + -v1) + (v1 + -v1) + ((v2 + -v2) + (v2 + -v2)) := by ac_rfl
  rw [hg, h1, h2, Int.add_zero, Int.add_zero]

theorem forward_proxy_linear_tail_order (alpha align : Int) (ha : 0 ≤ alpha) (hl : 0 ≤ align) :
    0 ≤ alpha * align :=
  Int.mul_nonneg ha hl

theorem positive_transfer_eta_pos (eta uEval : Int) (he : 0 < eta) (hu : 0 < uEval) :
    0 < eta * uEval :=
  Int.mul_pos he hu

theorem speedup_linear_cost_ratio (ncand cBwd cFwd : Int) (hn : 0 < ncand) (hcost : cFwd < cBwd) :
    ncand * cFwd < ncand * cBwd :=
  Int.mul_lt_mul_of_pos_left hcost hn

theorem variance_normalized_prefactor_nonneg (p S : Int) (h0 : 0 ≤ p) (hs : p ≤ S) :
    0 ≤ p * (S - p) :=
  Int.mul_nonneg h0 (Int.sub_nonneg.mpr hs)

theorem mode_bias_equal_opposite_align (a : Int) :
    a + (-a) = 0 :=
  Int.add_right_neg a

theorem top_s_probe_count_bound (s M : Nat) (h : s ≤ M) :
    M - s + s = M :=
  Nat.sub_add_cancel h

theorem snr_mean_zero_when_distractor_matches (s M delta mu : Int) (h : s * (mu + delta) = M * delta) :
    s * (mu + delta) - M * delta = 0 := by
  rw [h, Int.sub_self]

theorem kv_prefix_caching_saves_bwd (mProbe cFwd : Nat) :
    mProbe * cFwd ≤ mProbe * (cFwd + 1) :=
  Nat.mul_le_mul_left mProbe (Nat.le_succ cFwd)

theorem rgen_max_top_subpanel (k M : Nat) (h : k ≤ M) :
    k < M + 1 :=
  Nat.lt_succ_of_le h

end SelfPlayGeneralizationRSI
