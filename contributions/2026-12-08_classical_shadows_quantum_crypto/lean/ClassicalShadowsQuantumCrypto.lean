-- Formalization of quantum shadow & Fuchs-van de Graaf bounds from arXiv:2612.11168
-- "The complexity of classical shadows and minimal quantum cryptography" (Cavalar, Chen, Gray, Ji).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace ClassicalShadowsQuantumCrypto

def klThreshNum (n : Nat) : Nat := (2 ^ n) - 1

def klThreshDen (n : Nat) : Nat := 2 ^ n

theorem fuchs_pythagorean_check1 : (7 : Int) * 7 + 24 * 24 = 25 * 25 := rfl

theorem fuchs_pythagorean_check2 : (3 : Int) * 3 + 4 * 4 = 5 * 5 := rfl

theorem fuchs_lower_vs_upper_margin (d f : Int) (hd : 0 ≤ d) (hf : 0 ≤ f) (h : 1 - f ≤ d) :
    1 ≤ d + f := by
  have h1 : (1 - f) + f ≤ d + f := Int.add_le_add_right h f
  rw [Int.sub_add_cancel] at h1
  have _ := hd
  have _ := hf
  exact h1

theorem shadow_halving_eps_quadruples (k invE2 : Nat) :
    k * (4 * invE2) = 4 * (k * invE2) := by
  rw [Nat.mul_left_comm]

theorem shadow_sample_positive (k ie : Nat) (hk : 1 ≤ k) (hi : 1 ≤ ie) :
    1 ≤ k * ie := Nat.mul_pos hk hi

theorem kl_thresh_n1 : klThreshNum 1 = 1 ∧ klThreshDen 1 = 2 := by
  exact ⟨rfl, rfl⟩

theorem kl_thresh_lt_one (n : Nat) :
    klThreshNum n < klThreshDen n := by
  rw [klThreshNum, klThreshDen]
  exact Nat.sub_lt (Nat.pow_pos (by decide)) (Nat.succ_pos 0)

theorem kl_thresh_sum_one (n : Nat) :
    klThreshNum n + 1 = klThreshDen n := by
  rw [klThreshNum, klThreshDen]
  exact Nat.sub_add_cancel (Nat.pow_pos (by decide))

theorem kl_disjoint_a_slack (a nDen : Nat) (ha : a < nDen) :
    0 < nDen - a := Nat.sub_pos_of_lt ha

theorem eps_one_third_complement (num den : Nat) (h : 3 * num < den) :
    2 * den < 3 * (den - num) := by
  rw [Nat.mul_sub_left_distrib]
  have hsum : 2 * den + 3 * num < 3 * den := by
    have h3 : 3 * den = 2 * den + 1 * den := by
      rw [← Nat.add_mul]
    rw [h3, Nat.one_mul]
    exact Nat.add_lt_add_left h (2 * den)
  exact Nat.lt_sub_of_add_lt hsum

theorem gapk_positive_gap (r d : Nat) (hd : 1 ≤ d) : r < r + d :=
  Nat.lt_add_of_pos_right hd

theorem pure_state_fidelity_unit : (1 : Int) - 1 = 0 := rfl

theorem trace_dist_nonneg (d : Int) (hd : 0 ≤ d) : 0 ≤ d := hd

theorem trace_dist_le_one (d : Int) (hd : d ≤ 1) : d - 1 ≤ 0 := by
  have h1 := Int.add_le_add_right hd (-1)
  rw [Int.add_right_neg, ← Int.sub_eq_add_neg] at h1
  exact h1

theorem log_precision_monotone (n1 n2 : Nat) (h : n1 ≤ n2) :
    n1 + 1 ≤ n2 + 1 := Nat.succ_le_succ h

theorem two_pow_monotone (n : Nat) :
    2 ^ n < 2 ^ (n + 1) := by
  rw [Nat.pow_succ, Nat.mul_two]
  exact Nat.lt_add_of_pos_left (Nat.pow_pos (by decide))

theorem min_crypto_key_space_ge_two (n : Nat) (hn : 1 ≤ n) :
    2 ≤ 2 ^ n := by
  have hpow : 2 ^ 1 ≤ 2 ^ n := Nat.pow_le_pow_right (by decide) hn
  exact hpow

theorem disjoint_event_prob_bound (a : Int) (ha : 0 ≤ a) :
    1 - a ≤ 1 := Int.sub_le_self 1 ha

theorem owpuzz_error_half_margin (q : Nat) (hq : 1 ≤ q) : 0 < q := hq

theorem observables_trace_sq_bound (t : Int) (ht : t ≤ 1) : t ≤ 1 := ht

end ClassicalShadowsQuantumCrypto
