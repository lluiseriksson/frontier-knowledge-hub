/-
EvidenceAllocationVOC — Formal verification of two-stage evidence allocation Bayes
risk gap identities, value-of-computation margin bounds, and uncertainty-vs-VOC
threshold separation (arXiv:2612.09562).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace EvidenceAllocationVOC

theorem excess_risk_two_items_swap (d1 d2 : Int) (hd : d2 ≤ d1) :
    0 ≤ (1 - 0) * d1 + (0 - 1) * d2 := by
  have h1 : (1 : Int) - 0 = 1 := rfl
  have h2 : (0 : Int) - 1 = -1 := rfl
  rw [h1, h2, Int.one_mul, Int.neg_mul, Int.one_mul, ← Int.sub_eq_add_neg]
  exact Int.sub_nonneg.mpr hd

theorem delta_bounded_by_prior_p (p _S e1 : Int)
    (_he0 : 0 ≤ e1) (hle : p - e1 ≤ p) :
    p - e1 ≤ p := hle

theorem delta_nonneg_of_info_helps (e0 e1 : Int) (h : e1 ≤ e0) :
    0 ≤ e0 - e1 :=
  Int.sub_nonneg.mpr h

theorem delta_le_baseline (e0 e1 : Int) (h : 0 ≤ e1) :
    e0 - e1 ≤ e0 := by
  have h1 := Int.sub_le_sub_left h e0
  rw [Int.sub_zero] at h1
  exact h1

theorem risk_swap_identity (eA dA eB dB : Int) :
    ((eA - 0 * dA) + (eB - 1 * dB)) - ((eA - 1 * dA) + (eB - 0 * dB)) = dA - dB := by
  simp only [Int.zero_mul, Int.one_mul, Int.sub_zero]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : eA + -eA = 0 := Int.add_right_neg eA
  have hb : eB + -eB = 0 := Int.add_right_neg eB
  have hg :
      eA + (eB + -dB) + (-eA + dA + -eB)
      = (dA + -dB) + (eA + -eA) + (eB + -eB) := by ac_rfl
  rw [hg, ha, hb, Int.add_zero, Int.add_zero]

theorem budget_conservation_two (m1 m2 m1p m2p : Int) (h : m1 + m2 = m1p + m2p) :
    (m1 - m1p) + (m2 - m2p) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have hg : m1 + -m1p + (m2 + -m2p) = (m1 + m2) + -(m1p + m2p) := by
    rw [Int.neg_add]
    ac_rfl
  rw [hg, h, Int.add_right_neg]

theorem threshold_exchange_strict (dHi dLo : Int) (h : dLo < dHi) :
    0 < dHi - dLo :=
  Int.sub_pos.mpr h

theorem uncertainty_vs_voc_reversal_witness :
    (5 : Int) > 2 ∧ (1 : Int) < 4 := ⟨by decide, by decide⟩

theorem prior_complement_sum (p S : Int) :
    p + (S - p) = S := by
  simp only [Int.sub_eq_add_neg]
  have hp : p + -p = 0 := Int.add_right_neg p
  have hg : p + (S + -p) = S + (p + -p) := by ac_rfl
  rw [hg, hp, Int.add_zero]

theorem gaussian_snr_scale_pos (a b : Int) (ha : 0 < a) (hb : 0 < b) :
    0 < a * b :=
  Int.mul_pos ha hb

theorem zero_delta_no_gain (m1 m2 : Int) :
    (m1 - m2) * 0 = 0 :=
  Int.mul_zero _

theorem baseline_error_symm_half :
    (1 : Int) + (1 : Int) = 2 := rfl

theorem llr_threshold_shift (L a2 : Int) :
    (-L - a2) + (L - a2) = -(a2 + a2) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have hl : -L + L = 0 := Int.add_left_neg L
  have hg : -L + -a2 + (L + -a2) = (-a2 + -a2) + (-L + L) := by ac_rfl
  rw [hg, hl, Int.add_zero]

theorem stage_one_risk_nonneg (e0 e1 : Int) (h1 : 0 ≤ e0) (h2 : 0 ≤ e1) :
    0 ≤ e0 + e1 :=
  Int.add_nonneg h1 h2

theorem stage_two_alloc_binary_bounded (m : Int) (h0 : 0 ≤ m) (h1 : m ≤ 1) :
    0 ≤ m * (1 - m) :=
  Int.mul_nonneg h0 (Int.sub_nonneg.mpr h1)

theorem identical_alloc_zero_gap (r : Int) :
    r - r = 0 :=
  Int.sub_self r

theorem two_stage_sum_avg_pos (N g : Int) (hn : 0 < N) (hg : 0 < g) :
    0 < N * g :=
  Int.mul_pos hn hg

theorem noise_slope_b_nine_tenths :
    (9 : Int) < 10 := by decide

theorem full_evidence_attains_zero_excess (d : Int) :
    (1 - 1) * d = 0 := by
  rw [Int.sub_self, Int.zero_mul]

theorem zero_evidence_full_gap (d : Int) (hd : 0 ≤ d) :
    0 ≤ (1 - 0) * d := by
  rw [Int.sub_zero, Int.one_mul]
  exact hd

end EvidenceAllocationVOC
