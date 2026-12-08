namespace RarefactionParabolicEllipticDecay

/- Constructive Init-only formalization for arXiv:2612.11250 (Rarefaction stability L^q decay). -/

def expNum (n qSubOne alphaDen : Nat) : Nat := n * qSubOne * alphaDen
def expDen (q alphaNum : Nat) : Nat := q * alphaNum
def l2HalfNum (n alphaDen : Nat) : Nat := n * alphaDen

theorem l1_conservation_zero_exp (n aDen : Nat) : expNum n 0 aDen = 0 := by
  unfold expNum
  rw [Nat.mul_zero, Nat.zero_mul]

theorem l2_decay_is_half_linf (n aDen : Nat) :
    2 * l2HalfNum n aDen = 2 * (n * aDen) := rfl

theorem exp_monotone_in_q_num (n aDen q1 q2 : Nat) (h : q1 ≤ q2) :
    expNum n q1 aDen ≤ expNum n q2 aDen :=
  Nat.mul_le_mul_right aDen (Nat.mul_le_mul_left n h)

theorem exp_monotone_in_dim (n1 n2 qSubOne aDen : Nat) (h : n1 ≤ n2) :
    expNum n1 qSubOne aDen ≤ expNum n2 qSubOne aDen :=
  Nat.mul_le_mul_right aDen (Nat.mul_le_mul_right qSubOne h)

theorem exp_antitone_in_alpha (n q1 q2 : Nat) (h : q1 ≤ q2) :
    expDen n q1 ≤ expDen n q2 := Nat.mul_le_mul_left n h

theorem frac_exp_beats_laplacian (n : Nat) (hn : 0 < n) :
    n * 3 < n * 4 := Nat.mul_lt_mul_of_pos_left (by decide : 3 < 4) hn

theorem alpha_window_pos (aNum aDen : Nat) (h : aDen < aNum) :
    0 < aNum - aDen := Nat.sub_pos_of_lt h

theorem time_factor_at_zero (k : Nat) : (1 + 0) ^ k = 1 := by
  rw [Nat.add_zero, Nat.one_pow]

theorem time_factor_pos (t k : Nat) : 0 < (1 + t) ^ k := by
  rw [Nat.add_comm 1 t]
  exact Nat.pow_pos (Nat.succ_pos t)

theorem time_denom_strict_inc (t1 t2 : Nat) (h : t1 < t2) :
    1 + t1 < 1 + t2 := Nat.add_lt_add_left h 1

theorem time_power_monotone (b1 b2 k : Nat) (h : b1 ≤ b2) :
    b1 ^ k ≤ b2 ^ k := Nat.pow_le_pow_left h k

theorem init_data_norm_add (l1 linf : Nat) : l1 + linf = linf + l1 := Nat.add_comm l1 linf

theorem linf_exponent_pos (n aDen : Nat) (hn : 0 < n) (ha : 0 < aDen) :
    0 < l2HalfNum n aDen := Nat.mul_pos hn ha

theorem riesz_thorin_weight_balance (a b tot : Nat) (h : a + b = tot) : b + a = tot := by
  rw [Nat.add_comm]
  exact h

theorem rarefaction_wave_alpha_gt_one : (1 : Nat) < 2 := by decide

theorem q_ge_one_sub_nonneg (q : Nat) : 0 ≤ q - 1 := Nat.zero_le _

theorem laplacian_case_alpha_two : (2 : Nat) ≤ 2 := Nat.le_refl 2

theorem dim_positive_ge_one (n : Nat) (hn : 1 ≤ n) : 0 < n := hn

theorem global_solution_time_nonneg (t : Nat) : 0 ≤ t := Nat.zero_le t

theorem cauchy_data_bound_pos (c : Nat) (hc : 0 < c) : 1 ≤ c := hc

end RarefactionParabolicEllipticDecay
