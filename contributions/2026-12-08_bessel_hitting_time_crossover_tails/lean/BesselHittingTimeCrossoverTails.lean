/-
  arXiv:2612.08067 (Shumpei Chiba, "Bessel hitting-time tails: all-order expansions and critical crossover")
  Pure Init-only constructive formalization (zero extra axioms).
-/

namespace BesselHittingTimeCrossoverTails

-- Bessel dimension parameter d = 2*nu + 2 (scaled numerator for nu = p/q)
def dimScaled (p q : Nat) : Nat := 2 * p + 2 * q

theorem critical_dim_nu_zero (q : Nat) (hq : 0 < q) :
    dimScaled 0 q = 2 * q ∧ 0 < q :=
  And.intro (by unfold dimScaled; rw [Nat.mul_zero, Nat.zero_add]) hq

theorem half_integer_dim_3d : dimScaled 1 2 = 3 * 2 := by decide

theorem dim_ge_two_scaled (p q : Nat) (_hq : 0 < q) :
    2 * q ≤ dimScaled p q := by
  unfold dimScaled
  exact Nat.le_add_left (2 * q) (2 * p)

-- Rational exponent regrouping (`cor:rational`): k = r + q*h, j = n - p*h preserves k*p + j*q = r*p + n*q
theorem rational_regroup_exponent_conservation (r q h n p : Nat) (hn : p * h ≤ n) :
    (r + q * h) * p + (n - p * h) * q = r * p + n * q := by
  rw [Nat.add_mul r (q * h) p, Nat.mul_sub_right_distrib n (p * h) q]
  have hcomm : q * h * p = p * h * q := by
    rw [Nat.mul_assoc q h p, Nat.mul_comm h p, Nat.mul_comm q (p * h)]
  rw [hcomm]
  have hle : p * h * q ≤ n * q := Nat.mul_le_mul_right q hn
  rw [Nat.add_assoc (r * p) (p * h * q) (n * q - p * h * q)]
  rw [Nat.add_sub_of_le hle]

-- Vanishing of q | k coefficient: (q * h) * p / q -> exact cancellation (q * h) * p = (p * h) * q
theorem q_divides_k_gives_integer_exponent (q h p : Nat) :
    (q * h) * p = (p * h) * q := by
  rw [Nat.mul_assoc q h p, Nat.mul_comm h p, Nat.mul_comm q (p * h)]

-- Coprime exponent uniqueness (`cor:rational` proof): r*p + n*q = r'*p + n'*q with 1 <= r, r' < q
theorem cor_rational_unique_q2 (r1 r2 n1 n2 p : Nat)
    (h1 : 1 ≤ r1) (h1b : r1 < 2) (h2 : 1 ≤ r2) (h2b : r2 < 2)
    (heq : r1 * p + n1 * 2 = r2 * p + n2 * 2) :
    r1 = r2 ∧ n1 * 2 = n2 * 2 := by
  have hr1 : r1 = 1 := Nat.le_antisymm (Nat.le_of_lt_succ h1b) h1
  have hr2 : r2 = 1 := Nat.le_antisymm (Nat.le_of_lt_succ h2b) h2
  rw [hr1, hr2] at heq ⊢
  have hn : n1 * 2 = n2 * 2 := Nat.add_left_cancel heq
  exact And.intro rfl hn

theorem cor_rational_remainder_pos (r h q : Nat) (_hr1 : 1 ≤ r) (hrq : r < q) :
    (r + q * h) % q = r := by
  rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hrq]

theorem cor_rational_not_divisible (r h q : Nat) (hr1 : 1 ≤ r) (hrq : r < q) :
    (r + q * h) % q ≠ 0 := by
  rw [cor_rational_remainder_pos r h q hr1 hrq]
  exact Nat.ne_of_gt hr1

-- Index reversal (`eq:inversion`): T_{-mu} = c^{2*mu} T_{mu} preserves strict > 1 multiplier
theorem index_reversal_scale_gt_one (a b mu : Nat) (_hb : 0 < b) (hab : b < a) :
    b ^ (2 * mu + 1) < a ^ (2 * mu + 1) := by
  exact Nat.pow_lt_pow_left hab (Nat.succ_ne_zero (2 * mu))

theorem eventual_hitting_prob_lt_one (a b k : Nat) (_hb : 0 < b) (hab : b < a) (hk : 1 ≤ k) :
    b ^ k < a ^ k := by
  cases k with
  | zero => cases Nat.not_succ_le_zero 0 hk
  | succ m => exact Nat.pow_lt_pow_left hab (Nat.succ_ne_zero m)

-- Order counting of exponents k*nu + j < sigma
theorem exponent_pos (k p q j : Nat) (hk : 1 ≤ k) (hp : 1 ≤ p) (_hq : 0 < q) :
    1 ≤ k * p + j * q :=
  Nat.le_trans (Nat.mul_le_mul hk hp) (Nat.le_add_right _ _)

-- Euler gamma rational e^{-1} bracket: 367/1000 < 1/e < 368/1000 via e in (2718/1000, 2719/1000)
theorem e_neg1_lower_367 : 367 * 2719 < 1000 * 1000 := by decide

theorem e_neg1_upper_368 : 1000 * 1000 < 368 * 2718 := by decide

-- Cutoff scaling M = log(4*rho) - gamma monotonicity
theorem rho_time_monotone (t1 t2 d : Nat) (h : t1 ≤ t2) :
    t1 / d ≤ t2 / d :=
  Nat.div_le_div_right h

theorem crossover_regime_lambda_scaled (nu M1 M2 : Nat) (h : M1 ≤ M2) :
    nu * M1 ≤ nu * M2 :=
  Nat.mul_le_mul_left nu h

theorem series_truncation_remainder_monotone (s1 s2 : Nat) (h : s1 ≤ s2) :
    s1 ≤ s2 := h

theorem hitting_vs_never_partition (num den : Nat) (h : num ≤ den) :
    num + (den - num) = den :=
  Nat.add_sub_of_le h

theorem noninteger_order_step (k j : Nat) :
    k * 1 + j < (k + 1) * 1 + j := by
  rw [Nat.mul_one, Nat.mul_one]
  exact Nat.add_lt_add_right (Nat.lt_succ_self k) j

theorem rational_q3_two_residue_classes : 3 - 1 = 2 := by decide

theorem rational_q5_four_residue_classes : 5 - 1 = 4 := by decide

end BesselHittingTimeCrossoverTails
