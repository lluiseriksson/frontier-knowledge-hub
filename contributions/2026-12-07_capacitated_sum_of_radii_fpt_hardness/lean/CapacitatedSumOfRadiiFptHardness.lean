namespace CapacitatedSumOfRadiiFptHardness

def facilityCount (p : Nat) : Nat := p + 1

def uniformCap (m d : Nat) : Nat := m + d

def totalClients (m p d : Nat) : Nat :=
  m + p * m + (p + 1) * d

def hardnessOptCost (p q : Nat) : Nat :=
  1 + 3 * p - 2 * q

def softBound (bI bU : Nat) : Nat :=
  4 * bI + 2 * bU

theorem clients_exact_balance (m p d : Nat) :
    totalClients m p d = facilityCount p * uniformCap m d := by
  unfold totalClients facilityCount uniformCap
  have h1 : m + p * m = (p + 1) * m := by
    rw [Nat.add_mul, Nat.one_mul, Nat.add_comm (p * m) m]
  rw [h1, ← Nat.mul_add]

theorem q_le_alpha_opt_positive (p q : Nat) (hq : q <= p) :
    1 <= hardnessOptCost p q := by
  unfold hardnessOptCost
  have h2q : 2 * q <= 3 * p := by
    have h1 : 2 * q <= 2 * p := Nat.mul_le_mul_left 2 hq
    have h2 : 2 * p <= 3 * p := Nat.mul_le_mul_right p (by decide : 2 <= 3)
    exact Nat.le_trans h1 h2
  have h3 : 1 <= 1 + 3 * p - 2 * q := by
    rw [Nat.add_sub_assoc h2q]
    exact Nat.le_add_right 1 (3 * p - 2 * q)
  exact h3

theorem opt_equals_radius_decomposition (p q : Nat) (hq : q <= p) :
    hardnessOptCost p q = 1 + q + 3 * (p - q) := by
  unfold hardnessOptCost
  have h3p : 3 * p = 3 * q + 3 * (p - q) := by
    rw [← Nat.mul_add, Nat.add_sub_of_le hq]
  have h2q : 2 * q <= 3 * q := Nat.mul_le_mul_right q (by decide : 2 <= 3)
  have hdiff : 3 * q - 2 * q = q := by
    have ha : 3 * q = 2 * q + 1 * q := by
      rw [← Nat.add_mul]
    rw [ha, Nat.one_mul, Nat.add_sub_cancel_left]
  have hle : 2 * q <= 3 * q + 3 * (p - q) :=
    Nat.le_trans h2q (Nat.le_add_right (3 * q) (3 * (p - q)))
  rw [h3p, Nat.add_sub_assoc hle 1]
  rw [Nat.sub_add_comm h2q, hdiff, Nat.add_assoc]

theorem opt_zero_indep_upper (p : Nat) :
    hardnessOptCost p 0 = 1 + 3 * p := by
  unfold hardnessOptCost
  rw [Nat.mul_zero, Nat.sub_zero]

theorem opt_full_indep_lower (p : Nat) :
    hardnessOptCost p p = 1 + p := by
  unfold hardnessOptCost
  have h2p : 2 * p <= 3 * p := Nat.mul_le_mul_right p (by decide : 2 <= 3)
  have hdiff : 3 * p - 2 * p = p := by
    have ha : 3 * p = 2 * p + 1 * p := Nat.add_mul 2 1 p
    rw [ha, Nat.one_mul, Nat.add_sub_cancel_left]
  rw [Nat.add_sub_assoc h2p, hdiff]

theorem opt_monotone_in_q (p q1 q2 : Nat) (h : q1 <= q2) :
    hardnessOptCost p q2 <= hardnessOptCost p q1 := by
  unfold hardnessOptCost
  exact Nat.sub_le_sub_left (Nat.mul_le_mul_left 2 h) (1 + 3 * p)

theorem opt_gap_ratio_p_vs_zero (p : Nat) :
    hardnessOptCost p p <= hardnessOptCost p 0 :=
  opt_monotone_in_q p 0 p (Nat.zero_le p)

theorem remaining_edges_nonneg (m q d : Nat) (h : q * d <= m) :
    m - q * d + q * d = m :=
  Nat.sub_add_cancel h

theorem remaining_r_fit (p q d : Nat) (hq : q <= p) :
    (q + 1) * d <= (p + 1) * d :=
  Nat.mul_le_mul_right d (Nat.add_le_add_right hq 1)

theorem metric_triangle_2_le_1_add_1 : 2 <= 1 + 1 := by decide

theorem metric_triangle_2_le_1_add_3 : 2 <= 1 + 3 := by decide

theorem metric_triangle_2_le_3_add_3 : 2 <= 3 + 3 := by decide

theorem metric_triangle_3_le_1_add_2 : 3 <= 1 + 2 := by decide

theorem metric_triangle_3_le_2_add_3 : 3 <= 2 + 3 := by decide

theorem metric_triangle_1_le_2_add_1 : 1 <= 2 + 1 := by decide

theorem soft_bound_symm_add (bI bU : Nat) :
    softBound bI bU = 2 * (2 * bI + bU) := by
  unfold softBound
  rw [Nat.mul_add, ← Nat.mul_assoc]

theorem soft_bound_mono (bI1 bI2 bU1 bU2 : Nat) (hI : bI1 <= bI2) (hU : bU1 <= bU2) :
    softBound bI1 bU1 <= softBound bI2 bU2 := by
  unfold softBound
  exact Nat.add_le_add (Nat.mul_le_mul_left 4 hI) (Nat.mul_le_mul_left 2 hU)

theorem q3_cube_instance_check :
    totalClients 12 3 3 = facilityCount 3 * uniformCap 12 3 := by decide

theorem q3_cube_opt_check :
    hardnessOptCost 3 3 = 4 := by decide

theorem threshold_expected_factor_5 (s : Nat) :
    s <= 5 * s := by
  have h : 1 * s <= 5 * s := Nat.mul_le_mul_right s (by decide : 1 <= 5)
  rw [Nat.one_mul] at h
  exact h

end CapacitatedSumOfRadiiFptHardness
