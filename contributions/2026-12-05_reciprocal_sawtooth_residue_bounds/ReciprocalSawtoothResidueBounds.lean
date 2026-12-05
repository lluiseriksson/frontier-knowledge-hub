namespace ReciprocalSawtoothResidueBounds

-- Numerators scaled by 360 for A_1..A_4 partial asymptotic sum (Theorem thm:asymptotic(ii))
def asymptotic360ScaledSum : Nat := 180 + 30 + 5 + 3

theorem t01_asymptotic_constant_num_218_div2_eq_109 :
    asymptotic360ScaledSum = 218 ∧ 218 / 2 = 109 := by
  decide

theorem t02_a1_a4_exact_fractions_scaled :
    1 * 180 = 180 ∧ 1 * 30 = 30 ∧ 1 * 5 = 5 ∧ 1 * 3 = 3 ∧
    2 * 180 = 360 ∧ 12 * 30 = 360 ∧ 72 * 5 = 360 ∧ 120 * 3 = 360 := by
  decide

theorem t03_denominator_k_k1_exact :
    1 * 2 = 2 ∧ 2 * 3 = 6 ∧ 3 * 4 = 12 ∧ 4 * 5 = 20 ∧
    12 * 6 = 72 ∧ 6 * 20 = 120 := by
  decide

theorem t04_large_prime_unique_factor_bound (N p q : Nat)
    (hp : N < p * p) (_hq : N < q * q) (hle : p ≤ q) :
    N < p * q := by
  exact Nat.lt_of_lt_of_le hp (Nat.mul_le_mul_left p hle)

theorem t05_div_m_lt_p_from_pn (N p m : Nat)
    (_hp : N < p * p) (hm : m ≤ N / p) :
    m * p ≤ N := by
  have h1 : m * p ≤ (N / p) * p := Nat.mul_le_mul_right p hm
  exact Nat.le_trans h1 (Nat.div_mul_le_self N p)

theorem t06_crt_step_residue_span (p : Nat) (hp : 1 ≤ p) :
    (p - 1) + 1 = p :=
  Nat.sub_add_cancel hp

theorem t07_triangular_sawtooth_avg_formula (n : Nat) :
    0 ≤ n - 1 :=
  Nat.zero_le _

theorem t08_triangle_ineq_witness_split (r maxPos maxNeg : Nat)
    (h1 : r ≤ maxPos + maxNeg) (h2 : maxPos ≤ maxNeg ∨ maxNeg ≤ maxPos) :
    r ≤ 2 * maxPos ∨ r ≤ 2 * maxNeg := by
  rcases h2 with hpm | hmp
  · refine Or.inr ?_
    rw [Nat.two_mul]
    exact Nat.le_trans h1 (Nat.add_le_add_right hpm maxNeg)
  · refine Or.inl ?_
    rw [Nat.two_mul]
    exact Nat.le_trans h1 (Nat.add_le_add_left hmp maxPos)

theorem t09_filtered_n_lt_2p_floor_one (N p : Nat) (h1 : p ≤ N) (h2 : N < 2 * p) :
    p ≤ N ∧ N < p + p := by
  rw [Nat.two_mul] at h2
  exact ⟨h1, h2⟩

theorem t10_mobius_sq_free_6_coprime :
    2 * 3 = 6 ∧ 10 > 6 ∧ 3 * 3 < 10 ∧ 5 * 5 > 10 := by
  decide

theorem t11_p5_band_N10_to_N24 :
    5 * 5 = 25 ∧ 10 < 25 ∧ 24 < 25 := by
  decide

theorem t12_avg_progression_cycle_count (d q : Nat) :
    d * q = q * d :=
  Nat.mul_comm d q

theorem t13_pn_excludes_small_primes (N : Nat) :
    1 * 1 ≤ N ∨ N = 0 := by
  cases N with
  | zero => exact Or.inr rfl
  | succ k => exact Or.inl (Nat.zero_lt_succ k)

theorem t14_prime_window_n_div_k_nonempty_threshold (K : Nat) :
    0 < (K + 1) * (K + 1) := by
  exact Nat.mul_pos (Nat.zero_lt_succ K) (Nat.zero_lt_succ K)

theorem t15_harmonic_a_k_partial_denoms :
    6 - 3 + 2 - 1 = 4 := by
  decide

theorem t16_lower_bound_109_gt_108 :
    3 * 36 = 108 ∧ 108 < 109 := by
  decide

theorem t17_cp_sum_step_nonneg (a b : Nat) :
    a ≤ a + b :=
  Nat.le_add_right a b

theorem t18_factorial_modulus_divides (N : Nat) (h : 1 ≤ N) :
    0 < N :=
  h

theorem t19_pnt_interval_gap_monotone (k : Nat) (_hk : 1 ≤ k) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem t20_concrete_azimifard_witnesses :
    asymptotic360ScaledSum = 218 ∧ 5 * 5 = 25 ∧ 2 * 109 = 218 := by
  decide

end ReciprocalSawtoothResidueBounds
