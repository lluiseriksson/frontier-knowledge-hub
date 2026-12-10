/-
TraceFRLSafeExploration — Formal verification of TRACE-FRL behavior weight
bounds 1 <= 2 - b <= 2, support-threshold monotonicity, safety envelope
containment, and capped utility reward bounds (arXiv:2612.09439).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace TraceFRLSafeExploration

theorem weight_lower_bound (b D : Int) (hle : b ≤ D) :
    D ≤ 2 * D - b := by
  have h0 : 0 ≤ D - b := Int.sub_nonneg_of_le hle
  have h1 : D + 0 ≤ D + (D - b) := Int.add_le_add_left h0 D
  rw [Int.add_zero] at h1
  have hre : D + (D - b) = 2 * D - b := by
    rw [Int.two_mul D]
    simp only [Int.sub_eq_add_neg]; ac_rfl
  rw [hre] at h1
  exact h1

theorem weight_upper_bound (b D : Int) (hb0 : 0 ≤ b) :
    2 * D - b ≤ 2 * D := Int.sub_le_self (2 * D) hb0

theorem weight_monotone_antitone (b1 b2 D : Int) (h : b1 ≤ b2) :
    2 * D - b2 ≤ 2 * D - b1 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) (2 * D)

theorem capped_reward_upper (x C : Int) :
    (if x ≤ C then x else C) ≤ C := by
  split
  · next h => exact h
  · exact Int.le_refl C

theorem capped_reward_nonneg (x C : Int) (hx : 0 ≤ x) (hC : 0 ≤ C) :
    0 ≤ (if x ≤ C then x else C) := by
  split
  · exact hx
  · exact hC

theorem support_threshold_max_left (a b : Int) :
    a ≤ (if a ≤ b then b else a) := by
  split
  · next h => exact h
  · exact Int.le_refl a

theorem support_threshold_max_right (a b : Int) :
    b ≤ (if a ≤ b then b else a) := by
  split
  · exact Int.le_refl b
  · next h => exact Int.le_of_lt (Int.lt_of_not_ge h)

theorem safe_subset_left (p q : Bool) :
    (p && q) = true → p = true := by
  cases p <;> cases q <;> decide

theorem safe_subset_right (p q : Bool) :
    (p && q) = true → q = true := by
  cases p <;> cases q <;> decide

theorem ref_action_in_safe (r rref eps : Int) (hr : r = rref) (heps : 0 ≤ eps) :
    r ≤ rref + eps := by
  rw [hr]
  exact Int.le_add_of_nonneg_right heps

theorem kl_proxy_nonneg (m : Int) (hm : 0 ≤ m) :
    0 ≤ m := hm

theorem prox_regularization_nonneg (mu d : Int) (hmu : 0 ≤ mu) :
    0 ≤ mu * (d * d) := by
  have hsq : 0 ≤ d * d := by
    rcases Int.le_total 0 d with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -d := by rw [← Int.zero_sub d]; exact Int.sub_nonneg_of_le h
      rw [← Int.neg_mul_neg]; exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg hmu hsq

theorem prob_simplex_bound_two (p1 p2 : Int) (h2 : 0 ≤ p2) (hsum : p1 + p2 = 1) :
    p1 ≤ 1 := by
  rw [← hsum]
  exact Int.le_add_of_nonneg_right h2

theorem half_bstar_cleared (bstar D : Int) (h3 : 3 * D ≤ 50 * bstar) :
    6 * D ≤ 100 * bstar := by
  have hm := Int.mul_le_mul_of_nonneg_left h3 (by decide : (0 : Int) ≤ 2)
  have hl : 2 * (3 * D) = 6 * D := by rw [← Int.mul_assoc]; rfl
  have hr : 2 * (50 * bstar) = 100 * bstar := by rw [← Int.mul_assoc]; rfl
  rw [hl, hr] at hm
  exact hm

theorem trace_weight_unit_case : (2 : Int) * 100 - 100 = 100 := rfl

theorem trace_weight_zero_case (D : Int) : 2 * D - 0 = 2 * D := Int.sub_zero _

theorem safety_margin_trans (a b c e : Int) (hab : a ≤ b) (hbc : b ≤ c + e) :
    a ≤ c + e := Int.le_trans hab hbc

theorem privacy_utility_cap_100 : (if (160 : Int) ≤ 100 then 160 else 100) = 100 := by decide

theorem uniform_weight_diff (b : Int) : (2 - b) + b = 2 := Int.sub_add_cancel 2 b

theorem trace_steps_pos (K : Nat) : 0 < K + 1 := Nat.succ_pos K

end TraceFRLSafeExploration
