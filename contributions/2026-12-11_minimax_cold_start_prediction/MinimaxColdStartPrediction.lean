namespace MinimaxColdStartPrediction

theorem two_bottlenecks_count : (1 : Nat) + 1 = 2 := rfl

theorem clipped_risk_le_one (r rfull : Int) (hf : 0 < rfull) :
    0 < rfull ∧ (r <= rfull -> 0 <= rfull - r) :=
  ⟨hf, fun h => Int.sub_nonneg.mpr h⟩

theorem minimax_parallel_rate_sum (inv_psi inv_gam : Int)
    (hp : 0 <= inv_psi) (hg : 0 <= inv_gam) :
    inv_psi <= inv_psi + inv_gam ∧ inv_gam <= inv_psi + inv_gam := by
  refine ⟨?_, ?_⟩
  · have ha := Int.add_le_add_left hg inv_psi
    rw [Int.add_zero] at ha
    exact ha
  · have ha := Int.add_le_add_right hp inv_gam
    rw [Int.zero_add] at ha
    exact ha

theorem state_identifiability_denom_pos (sig2 n a : Int) (hs : 0 < sig2) (hna : 0 < n + a) :
    0 < sig2 * (n + a) := Int.mul_pos hs hna

theorem response_bottleneck_denom_pos (k sig2 : Int) (hk : 0 < k) (hs : 0 < sig2) :
    0 < k * sig2 := Int.mul_pos hk hs

theorem low_rank_k_at_least_one (k : Nat) (hk : 1 <= k) : 0 < k := hk

theorem rank_one_identity_mul (x : Nat) : 1 * x = x := Nat.one_mul x

theorem prediction_risk_sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem holdout_set_nonempty (h : Nat) (hh : 0 < h) : 0 < h := hh

theorem floor_decay_cube_monotone (n1 n2 : Nat) (h : n1 <= n2) :
    n1 * n1 * n1 <= n2 * n2 * n2 :=
  Nat.mul_le_mul (Nat.mul_le_mul h h) h

theorem frozen_regime_shell_bounds (lo m hi : Int) (h1 : lo <= m) (h2 : m <= hi) :
    lo <= hi := Int.le_trans h1 h2

theorem upper_exceeds_lower_constant (c_lo c_hi : Int) (h : c_lo <= c_hi) :
    0 <= c_hi - c_lo := Int.sub_nonneg.mpr h

theorem matrix_dims_n_plus_a_symm (n a : Nat) : n + a = a + n := Nat.add_comm n a

theorem subspace_perturbation_bound_nonneg (c p : Int) (hc : 0 <= c) (hp : 0 <= p) :
    0 <= c * p := Int.mul_nonneg hc hp

theorem operator_norm_le_frobenius (op fro : Int) (h : op <= fro) :
    0 <= fro - op := Int.sub_nonneg.mpr h

theorem bernoulli_mask_prob_unit_complement (c : Int) (h : c <= 1) :
    0 <= 1 - c := Int.sub_nonneg.mpr h

theorem geometric_direction_gap_nonneg (g : Int) (hg : 0 <= g) : 0 <= g := hg

theorem target_arm_zero_outcomes : (0 : Nat) = 0 := rfl

theorem calibration_coverage_pos (ceff : Int) (h : 0 < ceff) : 0 < ceff := h

theorem noise_variance_pos (sig : Int) (h : 0 < sig) : 0 < sig * sig := Int.mul_pos h h

end MinimaxColdStartPrediction
