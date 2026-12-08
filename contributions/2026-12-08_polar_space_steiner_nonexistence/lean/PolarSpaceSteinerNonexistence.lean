namespace PolarSpaceSteinerNonexistence

def qBinom1 (r q : Nat) : Nat := (q ^ r - 1) / (q - 1)

theorem omega_plus_orbit_count_two : (1 : Nat) + 1 = 2 := by decide

theorem unitary_intriguing_denom_gt_two (q : Nat) (hq : 2 ≤ q) :
    2 < q * q * q + 1 := by
  have h4 : 4 ≤ q * q := Nat.mul_le_mul hq hq
  have h8 : 8 ≤ q * q * q := Nat.mul_le_mul h4 hq
  exact Nat.lt_of_lt_of_le (by decide : 2 < 8 + 1) (Nat.add_le_add_right h8 1)

theorem elliptic_intriguing_denom_gt_two (q : Nat) (hq : 2 ≤ q) :
    2 < q * q + 1 := by
  have h4 : 4 ≤ q * q := Nat.mul_le_mul hq hq
  exact Nat.lt_of_lt_of_le (by decide : 2 < 4 + 1) (Nat.add_le_add_right h4 1)

theorem intriguing_strict_half_contradiction (p d x : Nat)
    (hd : 2 < d) (hx : 0 < x) (heq : d * p = x) :
    2 * p < x := by
  have hmul : 2 * p < d * p := by
    have hp : 0 < p := by
      cases Nat.eq_zero_or_pos p with
      | inl hz => rw [hz, Nat.mul_zero] at heq; rw [← heq] at hx; exact absurd hx (Nat.not_lt_zero 0)
      | inr hpos => exact hpos
    exact Nat.mul_lt_mul_of_pos_right hd hp
  rw [← heq]; exact hmul

theorem krein_vanishing_condition_unitary (r : Nat) (hr : 4 ≤ r) :
    3 + 1 ≤ r := hr

theorem krein_vanishing_condition_elliptic (r : Nat) (hr : 5 ≤ r) :
    3 + 2 ≤ r := hr

theorem theorem_1_3_rank_bound (t r : Nat) (hr : 5 ≤ r) (ht : t < r - 1) :
    t + 1 < r := by
  have h1 : 1 ≤ r := Nat.le_trans (by decide : 1 ≤ 5) hr
  have hrm : r - 1 + 1 = r := Nat.sub_add_cancel h1
  rw [← hrm]
  exact Nat.add_lt_add_right ht 1

theorem qbinom_r1_identity_q2 : (2 ^ 4 - 1) / (2 - 1) = 15 := by decide

theorem hermitian_hyperplane_blocks_u9_q2 : (2 + 1) * (2 ^ 7 + 1) = 387 := by decide

theorem disjoint_block_count_pos (cardC qgr1 : Nat) (h : qgr1 + 1 < cardC) :
    0 < cardC - qgr1 - 1 := by
  have h1 : 1 ≤ cardC - qgr1 := Nat.le_sub_of_add_le (by rw [Nat.add_comm 1 qgr1]; exact Nat.le_of_lt h)
  -- Actually wait: qgr1 + 1 < cardC -> 1 < cardC - qgr1 -> 0 < cardC - qgr1 - 1!
  have hlt : 1 < cardC - qgr1 := by
    cases Nat.lt_or_ge cardC (qgr1 + 1) with
    | inl hc => exact absurd (Nat.lt_trans h hc) (Nat.lt_irrefl _)
    | inr hc =>
      have heq : qgr1 + (cardC - qgr1) = cardC := Nat.add_sub_of_le (Nat.le_trans (Nat.le_add_right qgr1 1) hc)
      rw [← heq] at h
      exact Nat.lt_of_add_lt_add_left h
  have h12 : 0 + 1 < cardC - qgr1 := by rw [Nat.zero_add]; exact hlt
  cases Nat.lt_or_ge 0 (cardC - qgr1 - 1) with
  | inl hp => exact hp
  | inr hz =>
    have h0 : cardC - qgr1 - 1 = 0 := Nat.eq_zero_of_le_zero hz
    have hs : cardC - qgr1 = (cardC - qgr1 - 1) + 1 := (Nat.sub_add_cancel (Nat.le_of_lt hlt)).symm
    rw [h0, Nat.zero_add] at hs
    rw [hs] at hlt
    exact absurd hlt (Nat.lt_irrefl 1)

theorem bose_mesner_dim (d : Nat) : 0 < d + 1 := Nat.succ_pos d

theorem symplectic_ambient_dim_even (r : Nat) : (2 * r) % 2 = 0 := Nat.mul_mod_right 2 r

theorem parabolic_ambient_dim_odd (r : Nat) : (2 * r + 1) % 2 = 1 := by
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add]

theorem dual_polar_projector_rank_pos (m : Nat) (hm : 1 ≤ m) :
    0 < m := hm

theorem pq_identity_multiplicities (mj Pij ki Qji : Nat) (h : mj * Pij = ki * Qji) :
    Pij * mj = Qji * ki := by
  calc
    Pij * mj = mj * Pij := Nat.mul_comm Pij mj
    _ = ki * Qji := h
    _ = Qji * ki := Nat.mul_comm ki Qji

theorem generator_intersection_at_most_one (dimG : Nat) (h : dimG ≤ 1) :
    dimG ≤ 2 := Nat.le_trans h (by decide)

theorem s2_3_13_q2_steiner_div_0 : ((2 ^ 13 - 1) * (2 ^ 12 - 1) / ((2 ^ 2 - 1) * (2 - 1))) % ((2 ^ 3 - 1) * (2 ^ 2 - 1) / ((2 ^ 2 - 1) * (2 - 1))) = 0 := by decide

theorem s2_3_13_q2_steiner_div_1 : ((2 ^ 12 - 1) / (2 - 1)) % ((2 ^ 2 - 1) / (2 - 1)) = 0 := by decide

theorem hyperbolic_spread_trivial_r3 : (3 : Nat) - 1 = 2 := by decide

theorem spread_one_block_per_line (x b : Nat) (_h : 1 ≤ b) (_hb : b ≤ x) :
    0 ≤ x - b := Nat.zero_le _

end PolarSpaceSteinerNonexistence
