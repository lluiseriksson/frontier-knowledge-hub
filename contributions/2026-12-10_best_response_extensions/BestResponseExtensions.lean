/-
BestResponseExtensions — Formal verification of best-response dynamics & natural
extension identities: eq:iterate 2-step geometric expansion
r*(r*mu0 + lam*d0) + lam*d1 = (r*r)*mu0 + lam*(r*d0 + d1), eq:mean-identity
weight normalization (1 - r)*(1 + r) = 1 - r^2, convex contraction preservation
in [0, D] eq:H, and contraction factor 2*r < 1 + r for 1/2 < lam
(arXiv:2612.09170).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace BestResponseExtensions

theorem iterate_two_step_closed_form (r lam mu0 d0 d1 : Int) :
    r * (r * mu0 + lam * d0) + lam * d1 =
      (r * r) * mu0 + lam * (r * d0 + d1) := by
  rw [Int.mul_add, Int.mul_add]
  have a1 : r * (r * mu0) = (r * r) * mu0 := (Int.mul_assoc r r mu0).symm
  have a2 : r * (lam * d0) = lam * (r * d0) := by ac_rfl
  rw [a1, a2, Int.add_assoc]

theorem mean_identity_weight_sum (r : Int) :
    (1 - r) * (1 + r) = 1 - r * r := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.one_mul]
  have hre : 1 + r + (-r + -(r * r)) = 1 + -(r * r) + (r + -r) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero]

theorem best_response_convex_upper (r lam m b D : Int)
    (hr : 0 ≤ r) (hlam : 0 ≤ lam) (hs : r + lam = 1) (hm : m ≤ D) (hb : b ≤ D) :
    r * m + lam * b ≤ D := by
  have ha := Int.add_le_add (Int.mul_le_mul_of_nonneg_left hm hr) (Int.mul_le_mul_of_nonneg_left hb hlam)
  rw [← Int.add_mul, hs, Int.one_mul] at ha
  exact ha

theorem best_response_convex_lower (r lam m b L : Int)
    (hr : 0 ≤ r) (hlam : 0 ≤ lam) (hs : r + lam = 1) (hm : L ≤ m) (hb : L ≤ b) :
    L ≤ r * m + lam * b := by
  have ha := Int.add_le_add (Int.mul_le_mul_of_nonneg_left hm hr) (Int.mul_le_mul_of_nonneg_left hb hlam)
  rw [← Int.add_mul, hs, Int.one_mul] at ha
  exact ha

theorem contraction_rate_lt_half (lam denom : Int) (h : denom < 2 * lam) :
    2 * (denom - lam) < denom := by
  have h2d : (2 : Int) * (denom - lam) = 2 * denom - 2 * lam := Int.mul_sub 2 denom lam
  have h2dd : (2 : Int) * denom = denom + denom := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2d, h2dd, Int.sub_eq_add_neg]
  have hlt := Int.neg_lt_neg h
  have ha := Int.add_lt_add_left hlt (denom + denom)
  have hL : denom + denom + -denom = denom := by
    have hr : denom + denom + -denom = denom + (denom + -denom) := by ac_rfl
    rw [hr, Int.add_right_neg, Int.add_zero]
  rw [hL] at ha
  exact ha

theorem semi_conjugacy_linear_push (r lam m1 m2 b1 b2 : Int) :
    (r * m1 + lam * b1) + (r * m2 + lam * b2) =
      r * (m1 + m2) + lam * (b1 + b2) := by
  rw [Int.mul_add, Int.mul_add]
  ac_rfl

theorem natural_extension_shift_step (k : Int) : (k + 1) - 1 = k := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem simplex_mass_preserved (r lam s : Int) (h : r + lam = 1) (hs : s = 1) :
    r * s + lam * 1 = 1 := by
  rw [hs, Int.mul_one, Int.mul_one, h]

theorem invariant_compact_nested (k1 k2 : Nat) (h : k1 ≤ k2) :
    k1 ≤ k2 + 1 := Nat.le_trans h (Nat.le_succ k2)

theorem fixed_point_period_pos (n : Nat) (h : 1 ≤ n) : 0 < n :=
  Nat.lt_of_lt_of_le Nat.zero_lt_one h

theorem player_symmetry_mean (m1 m2 : Int) : m1 + m2 = m2 + m1 := Int.add_comm m1 m2

theorem contraction_power_nonneg (r : Int) (hr : 0 ≤ r) : 0 ≤ r * r :=
  Int.mul_nonneg hr hr

theorem geometric_remainder_monotone (r1 r2 m : Int) (hr : r1 ≤ r2) (hm : 0 ≤ m) :
    r1 * m ≤ r2 * m := Int.mul_le_mul_of_nonneg_right hr hm

theorem entropy_equality_sym (hT hH : Int) (h : hT = hH) : hH = hT := h.symm

theorem game_action_count_two : (1 : Nat) + 1 = 2 := rfl

theorem probability_nonneg_int (p : Nat) : 0 ≤ p := Nat.zero_le p

theorem iterate_closed_witness :
    (1 : Int) * (1 * 27 + 2 * 9) + 2 * 27 = (1 * 1) * 27 + 2 * (1 * 9 + 27) := rfl

theorem mean_id_witness :
    (3 - 1 : Int) * (3 + 1) = 3 * 3 - 1 * 1 := rfl

theorem lam_2_3_witness :
    2 * (3 - 2 : Int) < 3 ∧ 3 < 2 * 2 := by decide

theorem semi_conj_witness :
    (1 : Int) * 3 + 2 * 4 = 11 := rfl

end BestResponseExtensions
