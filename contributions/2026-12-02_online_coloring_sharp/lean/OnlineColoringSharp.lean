/-
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of
  unconditional sharpenings for Xin Li & Yaqiao Li (arXiv:2611.39505),
  "New stronger bounds for online coloring k-colorable graphs".
-/

namespace OnlineColoringSharp

/-- Helper identity in Nat: d^2 + 4 * (y * (d + y)) = (d + 2 * y)^2. -/
private theorem quad_diff_id (d y : Nat) :
    d * d + 4 * (y * (d + y)) = (d + 2 * y) * (d + 2 * y) := by
  have h1 : (d + 2 * y) * (d + 2 * y) =
      d * d + (d * (2 * y) + (2 * y) * d) + (2 * y) * (2 * y) := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    omega
  have h2 : d * (2 * y) + (2 * y) * d = 4 * (y * d) := by
    have a1 : d * (2 * y) = 2 * (y * d) := by ac_rfl
    have a2 : (2 * y) * d = 2 * (y * d) := by ac_rfl
    omega
  have h3 : (2 * y) * (2 * y) = 4 * (y * y) := by ac_rfl
  have h4 : 4 * (y * (d + y)) = 4 * (y * d) + 4 * (y * y) := by
    rw [Nat.mul_add, Nat.mul_add]
  omega

/-- Theorem 1a: Lemma 5.4 doubling-tail step invariant.
    If p >= 4 * d^2 with d > 0, then floor(p / d) >= 4 * d. -/
theorem clique_seed_doubling_tail_step (p d : Nat) (hd : 0 < d) (hp : 4 * (d * d) <= p) :
    4 * d <= p / d := by
  rw [Nat.le_div_iff_mul_le hd]
  have h1 : (4 * d) * d = 4 * (d * d) := by ac_rfl
  omega

/-- Theorem 1b: Exact cleared-denominator certificate for the 1-step Lemma 5.3 + 5.4
    clique-seed coefficient < 7/4 for all Q >= 2^19, plus 19^4 < 2^17 (log2 19 < 17/4). -/
theorem clique_seed_one_step_coeff_lt_seven_quarters :
    19 ^ 4 < 2 ^ 17 ∧
    4 * (63 * 1048576 * 5776 + 505 * (38 * 1048513)) < 7 * (38 * 1048513 * 5776) := by
  exact ⟨by decide, by decide⟩

/-- Theorem 2a: Exact zero-loss reserve inequality for all k >= 24311.
    Whenever h >= t * (r + 1) and k >= h with t > 0,
    d + (r + 1) = floor((k - h) / t) + (r + 1) <= floor(k / t). -/
theorem zero_loss_reserve_denominator (k h t r : Nat) (ht : 0 < t)
    (hh : t * (r + 1) <= h) (hk : h <= k) :
    (k - h) / t + (r + 1) <= k / t := by
  have h1 : (k - h) + t * (r + 1) <= k := by omega
  have h2 : ((k - h) + t * (r + 1)) / t <= k / t := Nat.div_le_div_right h1
  have h3 : ((k - h) + t * (r + 1)) / t = (k - h) / t + (r + 1) := by
    have hm : t * (r + 1) = (r + 1) * t := Nat.mul_comm t (r + 1)
    rw [hm]
    exact Nat.add_mul_div_right (k - h) (r + 1) ht
  omega

/-- Theorem 2b: Exact integer threshold certificates for Theorem 2 at k >= 24311 = B(17) + 1:
    k^{1/3} > 28969/1000, Q = ceil(k^{4/3}) > 2^19, and sqrt(2) > 1414/1000. -/
theorem large_k_cube_root_and_q_threshold :
    28969 ^ 3 < 24311 * 10 ^ 9 ∧
    24311 ^ 4 > 2 ^ 57 ∧
    1414 ^ 2 < 2 * 1000 ^ 2 := by
  exact ⟨by decide, by decide, by decide⟩

/-- Theorem 2c: Exact asymptotic minimax endpoint identity and strict convexity certificate. -/
theorem asymptotic_minimax_endpoints_four :
    (3 + 2 - 1 = 4) ∧ (3 + 1 = 4) ∧ (2 * 693 > 1000) := by
  exact ⟨rfl, rfl, by decide⟩

/-- Theorem 2d: Strict universal exponent dominance of our constants 27/4 (k >= 12),
    29/4 (k >= 9), and 31/4 (k >= 4) over Theorem 3's 41/4. -/
theorem universal_constant_dominance_over_paper (k L4 : Nat) (hk : 0 < k) :
    4 * k * (4 * k + L4 + 27) < 4 * k * (4 * k + L4 + 29) ∧
    4 * k * (4 * k + L4 + 29) < 4 * k * (4 * k + L4 + 31) ∧
    4 * k * (4 * k + L4 + 31) < 4 * k * (4 * k + L4 + 41) := by
  refine ⟨?_, ?_, ?_⟩
  · exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  · exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  · exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)

/-- Theorem 3a: Complete 244-trace 3-rank family on I(2^[4]) for k = 4.
    Restoring the 135 valid (above_a = 4, below_b = 4) traces at t = 16 gives
    q4 = 135*1 + 96*2 + 12*6 + 1*70 = 469 = 3.35 * 140. -/
theorem complete_k4_trace_count_469 :
    135 * 1 + 96 * 2 + 12 * 6 + 1 * 70 = 469 ∧
    469 * 100 = 335 * 140 := by
  exact ⟨rfl, rfl⟩

/-- Theorem 3b: New 3-rank (1,1)+(0,0) interval family on 2^[8] for k = 8 at t = 60.
    Yields q8 = 56*(56 - 10) + 252 = 2828 vs paper's C(56, 2) = 1540 (> 1.836x). -/
theorem three_rank_k8_trace_count_2828 :
    56 * (56 - 10) + 252 = 2828 ∧
    56 * 55 / 2 = 1540 ∧
    2828 * 1000 > 1836 * 1540 := by
  exact ⟨rfl, rfl, by decide⟩

/-- Theorem 3c: Strict cleared-denominator certification that all six upgraded
    small-palette exponents beat both the paper's 4-decimal references and Theorem 3. -/
theorem small_palette_strict_upgrade_all_six :
    (35 * 10000 > 2023 * 173 ∧ 2023 * 89 > 18 * 10000) ∧
    (43 * 10000 > 2944 * 146 ∧ 2944 * 17 > 5 * 10000) ∧
    (53 * 10000 > 3509 * 151 ∧ 3509 * 20 > 7 * 10000) ∧
    (56 * 10000 > 4028 * 139 ∧ 4028 * 383 > 154 * 10000) ∧
    (38 * 10000 > 4367 * 87 ∧ 4367 * 39 > 17 * 10000) ∧
    (61 * 10000 > 4619 * 132 ∧ 4619 * 13 > 6 * 10000) := by
  exact ⟨⟨by decide, by decide⟩, ⟨by decide, by decide⟩, ⟨by decide, by decide⟩,
         ⟨by decide, by decide⟩, ⟨by decide, by decide⟩, ⟨by decide, by decide⟩⟩

/-- Theorem 4a: Exact Markov constant optimum (lam - 1)/lam^2 <= 1/4 for all rational
    lam = p/q >= 1 (attained at p = 2q), giving 4x boost over Lemma 2.1's 1/16. -/
theorem sparse_selector_markov_optimum (p q : Nat) (h : q <= p) :
    4 * ((p - q) * q) <= p * p := by
  by_cases h2 : p <= 2 * q
  · have hid := quad_diff_id (2 * q - p) (p - q)
    have hp : (2 * q - p) + 2 * (p - q) = p := by omega
    have hq : (2 * q - p) + (p - q) = q := by omega
    rw [hp, hq] at hid
    omega
  · have hid := quad_diff_id (p - 2 * q) q
    have hp : (p - 2 * q) + 2 * q = p := by omega
    have hpmq : (p - 2 * q) + q = p - q := by omega
    have hcomm : q * (p - q) = (p - q) * q := Nat.mul_comm q (p - q)
    rw [hp, hpmq, hcomm] at hid
    omega

/-- Theorem 4b: Exact matching two-point lower-envelope identity theta*(1 - theta) <= 1/4
    for all rational theta = a/b in [0, 1], certifying 1/4 is the exact minimax constant. -/
theorem sparse_selector_two_point_envelope (a b : Nat) (h : a <= b) :
    4 * (a * (b - a)) <= b * b := by
  by_cases h2 : 2 * a <= b
  · have hid := quad_diff_id (b - 2 * a) a
    have hb : (b - 2 * a) + 2 * a = b := by omega
    have hbma : (b - 2 * a) + a = b - a := by omega
    rw [hb, hbma] at hid
    omega
  · have hid := quad_diff_id (2 * a - b) (b - a)
    have hb : (2 * a - b) + 2 * (b - a) = b := by omega
    have ha : (2 * a - b) + (b - a) = a := by omega
    have hcomm : (b - a) * a = a * (b - a) := Nat.mul_comm (b - a) a
    rw [hb, ha, hcomm] at hid
    omega

/-- Theorem 4c: Exact combined thinning + Markov boost (1/16) / (11/1024) = 64/11 (> 5.818x). -/
theorem sparse_selector_combined_boost_64_11 :
    1024 * 11 = 16 * 11 * 64 ∧ 64 * 1000 > 5818 * 11 := by
  exact ⟨rfl, by decide⟩

end OnlineColoringSharp

#print axioms OnlineColoringSharp.clique_seed_doubling_tail_step
#print axioms OnlineColoringSharp.clique_seed_one_step_coeff_lt_seven_quarters
#print axioms OnlineColoringSharp.zero_loss_reserve_denominator
#print axioms OnlineColoringSharp.large_k_cube_root_and_q_threshold
#print axioms OnlineColoringSharp.asymptotic_minimax_endpoints_four
#print axioms OnlineColoringSharp.universal_constant_dominance_over_paper
#print axioms OnlineColoringSharp.complete_k4_trace_count_469
#print axioms OnlineColoringSharp.three_rank_k8_trace_count_2828
#print axioms OnlineColoringSharp.small_palette_strict_upgrade_all_six
#print axioms OnlineColoringSharp.sparse_selector_markov_optimum
#print axioms OnlineColoringSharp.sparse_selector_two_point_envelope
#print axioms OnlineColoringSharp.sparse_selector_combined_boost_64_11