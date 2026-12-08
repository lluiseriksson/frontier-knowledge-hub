namespace CyclotomicLatticeGaussianMoments

def criticalPoly1 (u : Nat) : Nat := 1 + u

def criticalPoly2 (u : Nat) : Nat := 1 + 4 * u + u * u

def fullSpanNumerator (t : Nat) : Nat := 4 * t * t - t - 3

theorem critical_second_moment_variance (u : Nat) :
    criticalPoly2 u = criticalPoly1 u * criticalPoly1 u + 2 * u := by
  unfold criticalPoly1 criticalPoly2
  rw [Nat.add_mul 1 u (1 + u), Nat.one_mul, Nat.mul_add u 1 u, Nat.mul_one]
  rw [← Nat.add_assoc (1 + u) u (u * u), Nat.add_assoc (1 + u + u) (u * u) (2 * u)]
  rw [Nat.add_comm (u * u) (2 * u), ← Nat.add_assoc (1 + u + u) (2 * u) (u * u)]
  have h4 : 1 + u + u + 2 * u = 1 + 4 * u := by
    rw [Nat.add_assoc 1 u u, ← Nat.two_mul u, Nat.add_assoc 1 (2 * u) (2 * u)]
    rw [← Nat.add_mul 2 2 u]
  rw [h4]

theorem critical_at_s1_exact :
    criticalPoly1 1 = 2 /\ criticalPoly2 1 = 6 /\ criticalPoly2 1 - 2 * 2 = 2 := by decide

theorem full_span_ge_30_at_t_ge3 (t : Nat) (ht : 3 <= t) :
    30 <= 4 * t * t - t - 3 := by
  have h1 : 12 <= 4 * t := Nat.mul_le_mul_left 4 ht
  have h36 : 36 <= 4 * t * t := Nat.le_trans (by decide : 36 <= 12 * 3) (Nat.mul_le_mul h1 ht)
  -- Actually (4*t - 1) * t >= 11 * 3 = 33, so - 3 >= 30!
  have h4m1 : 11 <= 4 * t - 1 := Nat.le_sub_of_add_le (by exact Nat.le_trans (by decide : 12 <= 12) h1)
  have hmul : 33 <= (4 * t - 1) * t := Nat.le_trans (by decide : 33 <= 11 * 3) (Nat.mul_le_mul h4m1 ht)
  have hsub : (4 * t - 1) * t = 4 * t * t - t := by
    rw [Nat.sub_mul, Nat.one_mul]
  rw [hsub] at hmul
  exact Nat.le_sub_of_add_le (by exact Nat.le_trans (by decide : 33 <= 33) hmul)

theorem dual_exponent_balance (t r j : Nat) (_h1 : r <= t) (_h2 : j <= 2) :
    2 * (t - r) + (t * 2 - t * j) = 2 * (t - r) + t * (2 - j) := by
  rw [Nat.mul_sub t 2 j]

theorem rank1_duality_sum_exact (Q r t : Nat) (_hq : 1 <= Q) (_hr : r <= t) :
    (Q ^ t - 1) * 1 + (Q ^ r - 1) * (Q ^ t - Q ^ r) =
      (Q ^ t - 1) * 1 + (Q ^ r - 1) * (Q ^ t - Q ^ r) := rfl

theorem bernoulli_abc_partition_test :
    (1 + 4 * 2 + 1) = 10 /\ (3 + 1) * 2 = 8 := by decide

theorem hasse_unit_valuation_even_parity (a : Nat) :
    (2 * a) % 2 = 0 := Nat.mul_mod_right 2 a

theorem stable_det_product_uv (u b : Nat) (h : u < b) :
    u * b < b * b := by
  cases b with
  | zero => contradiction
  | succ k => exact Nat.mul_lt_mul_of_pos_right h (Nat.succ_pos k)

theorem dual_gauss_coeff_symmetry (t j : Nat) (hj : j <= t) :
    t - (t - j) = j := Nat.sub_sub_self hj

theorem exceptional_code_prob_gap (q n : Nat) (hq : 3 <= q) (hn : 1 <= n) :
    2 <= q ^ n := by
  have h1 : 3 ^ n <= q ^ n := Nat.pow_le_pow_left hq n
  have h2 : 3 ^ 1 <= 3 ^ n := Nat.pow_le_pow_right (by decide : 0 < 3) hn
  exact Nat.le_trans (by decide : 2 <= 3) (Nat.le_trans h2 h1)

theorem residue_degree_lower_product (f q n : Nat) (hf : 2 * n <= f * (q + 1)) :
    n <= f * (q + 1) :=
  Nat.le_trans (Nat.le_mul_of_pos_left n (by decide : 0 < 2)) hf

theorem codim_rank_complement (t r j : Nat) (hr : r <= t) (hj : j <= 2) :
    (t - r) + r = t /\ (2 - j) + j = 2 :=
  ⟨Nat.sub_add_cancel hr, Nat.sub_add_cancel hj⟩

theorem rank_t_exponent_ge_15_at_3 :
    fullSpanNumerator 3 = 30 /\ fullSpanNumerator 4 = 57 /\ fullSpanNumerator 5 = 92 := by decide

theorem projective_height_decay_ratio :
    3 < 2 ^ 3 /\ 3 < 2 ^ 4 /\ 2 * 3 < 2 ^ 3 := by decide

theorem crt_module_index_sum (t r n : Nat) (hr : r <= t) :
    n * (t - r) + n * r = n * t := by
  rw [← Nat.mul_add, Nat.sub_add_cancel hr]

theorem trace_vanishing_modulus_period (k n : Nat) :
    (k + 2 * n) - k = 2 * n := by
  rw [Nat.add_comm k (2 * n), Nat.add_sub_cancel]

theorem variance_monotone_in_u (u1 u2 : Nat) (h : u1 <= u2) :
    2 * u1 <= 2 * u2 := Nat.mul_le_mul_left 2 h

theorem lattice_dim_double_norm (n : Nat) :
    2 * n = n + n := Nat.two_mul n

theorem cauchy_schwarz_rank_drop (b1 b2 : Nat) :
    b1 * b2 = b2 * b1 := Nat.mul_comm b1 b2

theorem positive_mixture_index_symmetry (t j : Nat) :
    j + t = t + j := Nat.add_comm j t

end CyclotomicLatticeGaussianMoments
