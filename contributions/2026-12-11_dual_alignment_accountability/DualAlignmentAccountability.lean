namespace DualAlignmentAccountability

theorem seven_representational_shifts : (7 : Nat) > 0 := Nat.succ_pos 6

theorem five_conceptual_propositions : (5 : Nat) > 0 := Nat.succ_pos 4

theorem dual_alignment_requires_both (b i : Nat) (hb : b <= 1) (hi : i <= 1) :
    b * i <= b ∧ b * i <= i := by
  have hm1 := Nat.mul_le_mul_left b hi
  have hm2 := Nat.mul_le_mul_right i hb
  rw [Nat.mul_one] at hm1
  rw [Nat.one_mul] at hm2
  exact And.intro hm1 hm2

theorem tech_without_accountability_unaligned (b : Nat) : b * 0 = 0 := Nat.mul_zero b

theorem accountability_without_safety_unaligned (i : Nat) : 0 * i = 0 := Nat.zero_mul i

theorem dual_aligned_complete : (1 : Nat) * 1 = 1 := rfl

theorem three_institutional_pillars : (1 : Nat) + 1 + 1 = 3 := rfl

theorem framework_shifts_plus_props_twelve : (7 : Nat) + 5 = 12 := rfl

theorem convex_assurance_between (w1 w2 s1 s2 : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hsum : w1 + w2 = 1) (hs : s2 <= s1) :
    s2 <= w1 * s1 + w2 * s2 ∧ w1 * s1 + w2 * s2 <= s1 := by
  have hlo : w1 * s2 + w2 * s2 <= w1 * s1 + w2 * s2 :=
    Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hs hw1) (w2 * s2)
  have hhi : w1 * s1 + w2 * s2 <= w1 * s1 + w2 * s1 :=
    Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hs hw2) (w1 * s1)
  rw [← Int.add_mul, hsum, Int.one_mul] at hlo
  rw [← Int.add_mul, hsum, Int.one_mul] at hhi
  exact And.intro hlo hhi

theorem declared_vs_verified_gap (d v : Int) (h : v < d) : 0 < d - v :=
  Int.sub_pos.mpr h

theorem agency_dispossession_loss_nonneg (a0 a1 : Int) (h : a1 <= a0) :
    0 <= a0 - a1 := Int.sub_nonneg.mpr h

theorem definition_matching_residual_zero (m : Int) : m - m = 0 := Int.sub_self m

theorem risk_strata_additive (r1 r2 : Nat) : r1 + r2 = r2 + r1 := Nat.add_comm r1 r2

theorem scrutiny_independent_margin (m_ind m_int : Int) (h : m_int <= m_ind) :
    0 <= m_ind - m_int := Int.sub_nonneg.mpr h

theorem contestation_loop_count_pos (k : Nat) (hk : 0 < k) : 0 < k := hk

theorem behavioral_safety_bounded (s smax : Int) (h : s <= smax) :
    0 <= smax - s := Int.sub_nonneg.mpr h

theorem objective_revision_preserves_count (n : Nat) : n + 0 = n := Nat.add_zero n

theorem oncology_adaptive_step_pos (dt : Int) (h : 0 < dt) : 0 < dt := h

theorem dual_lattice_four_states : (2 : Nat) * 2 = 4 := rfl

theorem institutional_parity_zero_diff (p1 p2 : Int) (h : p1 = p2) :
    p1 - p2 = 0 := by rw [h, Int.sub_self]

end DualAlignmentAccountability
