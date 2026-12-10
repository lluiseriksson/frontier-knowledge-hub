namespace ClusteredRateSplitting

theorem rs_precoder_power_split (pc p1 p2 pMax : Int)
    (h : pc + p1 + p2 <= pMax) :
    pc + (p1 + p2) <= pMax := by
  rw [← Int.add_assoc]
  exact h

theorem ooc_diagonal_block_zero (s : Int) : 0 * s = 0 :=
  Int.zero_mul s

theorem sinr_denom_monotone (sig d1 d2 : Int)
    (hs : 0 <= sig) (hd : d1 <= d2) :
    sig * d1 <= sig * d2 :=
  Int.mul_le_mul_of_nonneg_left hd hs

theorem ooc_mitigation_denom_drop (intra ooc1 ooc2 noise : Int)
    (h : ooc2 <= ooc1) :
    intra + ooc2 + noise <= intra + ooc1 + noise := by
  have h1 := Int.add_le_add_left h intra
  exact Int.add_le_add_right h1 noise

theorem csi_variance_decomposition (tau2 varG varHat varTil : Int)
    (h : tau2 * varG = varHat + varTil) :
    tau2 * varG - varHat = varTil := by
  rw [h]
  have h1 : (varHat + varTil) - varHat = varTil + (varHat + -varHat) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [h1, Int.add_right_neg, Int.add_zero]

theorem channel_estimate_linearity (gHat gTil : Int) :
    gHat + gTil = gTil + gHat :=
  Int.add_comm gHat gTil

theorem common_rate_allocation_sum (c1 c2 cTot : Int)
    (h : c1 + c2 = cTot) (h1 : 0 <= c1) (h2 : 0 <= c2) :
    c1 <= cTot ∧ c2 <= cTot := by
  constructor
  · rw [← h]
    have ht := Int.add_le_add_left h2 c1
    simpa only [Int.add_zero] using ht
  · rw [← h]
    have ht := Int.add_le_add_right h1 c2
    simpa only [Int.zero_add] using ht

theorem transmit_vector_norm_add (xc xp : Int)
    (hc : 0 <= xc * xc) (hp : 0 <= xp * xp) :
    0 <= xc * xc + xp * xp :=
  Int.add_nonneg hc hp

theorem orthogonal_streams_cross_zero (a b c d : Int)
    (h : a * c + b * d = 0) :
    (a * c + b * d) * 2 = 0 := by
  rw [h, Int.zero_mul]

theorem cluster_interference_sum_split (iSame iOoc noise : Int) :
    (iSame + iOoc) + noise = iSame + (iOoc + noise) :=
  Int.add_assoc iSame iOoc noise

theorem noise_variance_positive (n : Int) (hn : 0 < n) (sig : Int) (hs : 0 <= sig) :
    0 <= sig + n := by
  have h1 := Int.add_le_add hs (Int.le_of_lt hn)
  simpa only [Int.add_zero] using h1

theorem offdiag_ooc_count_per_cluster (C : Nat) (hC : 1 <= C) :
    (C - 1) + 1 = C :=
  Nat.sub_add_cancel hC

theorem total_cluster_pairs_offdiag (C : Nat) :
    C * (C - 1) <= C * C :=
  Nat.mul_le_mul_left C (Nat.sub_le C 1)

theorem common_stream_per_cluster_count (C K : Nat) :
    C + C * K = C * (1 + K) := by
  rw [Nat.mul_add, Nat.mul_one]

theorem mmse_estimation_error_bound (zeta sigma2 : Int)
    (hz : 0 <= zeta) (hs : 0 <= sigma2) :
    0 <= zeta * (1 + 2 * sigma2) :=
  Int.mul_nonneg hz (Int.add_nonneg (Int.natCast_nonneg 1) (Int.mul_nonneg (Int.natCast_nonneg 2) hs))

theorem sinr_cross_mult_equivalence (sA dA sB dB : Int)
    (h : sA * dB = sB * dA) :
    sB * dA = sA * dB :=
  h.symm

theorem desired_signal_nonneg (g p : Int) :
    0 <= (g * p) * (g * p) := by
  match Int.le_total 0 (g * p) with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -(g * p) := by
      have ht := Int.add_le_add_right h (-(g * p))
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-(g * p)) * (-(g * p)) = (g * p) * (g * p) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem two_step_precoding_scale (tau x : Int) (ht : 0 <= tau) :
    0 <= (tau * tau) * (x * x) := by
  have hx : 0 <= x * x := by
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -x := by
        have ht2 := Int.add_le_add_right h (-x)
        rw [Int.zero_add, Int.add_right_neg] at ht2
        exact ht2
      have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg (Int.mul_nonneg ht ht) hx

theorem rate_gap_between_policies (rNew rOld : Int) (h : rOld <= rNew) :
    0 <= rNew - rOld :=
  Int.sub_nonneg_of_le h

theorem weighted_sum_rate_monotone (w r1 r2 : Int) (hw : 0 <= w) (hr : r1 <= r2) :
    w * r1 <= w * r2 :=
  Int.mul_le_mul_of_nonneg_left hr hw

end ClusteredRateSplitting
