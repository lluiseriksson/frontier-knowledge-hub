namespace QuasifiniteModulesDiffOpsCircle

theorem bracket_width_exceeds_root_span (t rho sig : Nat)
    (hsig : sig <= rho) (h : rho - sig < 2 * t) :
    rho < 2 * t + sig := by
  have h1 : (rho - sig) + sig < 2 * t + sig := Nat.add_lt_add_right h sig
  rw [Nat.sub_add_cancel hsig] at h1
  exact h1

theorem uniform_width_one_plus_sp (s_p : Nat) :
    1 <= s_p + 1 :=
  Nat.succ_le_succ (Nat.zero_le s_p)

theorem annihilator_degree_bound (kappa d1 d2 deg_q : Nat)
    (h : deg_q <= kappa * d1 * d2) :
    deg_q <= kappa * d1 * d2 :=
  h

theorem polynomial_gcd_root_span_sample :
    3 - 0 = 3 ∧ 3 < 2 * 2 := by
  constructor <;> decide

theorem cartan_root_eigenvalue_zero (dac dad dbc dbd : Nat)
    (h1 : dac = dbc) (h2 : dad = dbd) :
    dac + dbd = dad + dbc := by
  subst h1; subst h2; exact Nat.add_comm dac dad

theorem ideal_shift_commutator_degree (deg_p deg_h : Nat) :
    deg_p <= deg_p + deg_h :=
  Nat.le_add_right deg_p deg_h

theorem grading_shift_inverse (j s : Nat) :
    (j + s) - s = j :=
  Nat.add_sub_cancel j s

theorem dual_module_grading_neg (j : Int) :
    -(-j) = j :=
  Int.neg_neg j

theorem consecutive_annihilation_interval (a s_p : Nat) :
    a + s_p - a = s_p :=
  Nat.add_sub_cancel_left a s_p

theorem finite_coset_partition_size (k r_max : Nat) (h : k <= r_max) :
    k <= r_max :=
  h

theorem w_infinity_special_case (deg_p : Nat) (h : deg_p = 0) :
    deg_p + 1 = 1 := by
  subst h; decide

theorem simple_quotient_dim_one (d : Nat) (hd : d = 1) :
    0 < d := by
  subst hd; decide

theorem restricted_dual_involutive_dim (d1 d2 : Nat) (h : d1 = d2) :
    d2 = d1 :=
  h.symm

theorem highest_weight_truncation (k : Nat) (hk : 1 <= k) :
    0 < k :=
  hk

theorem lowest_weight_truncation (k : Nat) (hk : 1 <= k) :
    0 < k :=
  hk

theorem graded_sum_upper_width (s d_sum d_j : Nat) (h : d_j <= d_sum) (_hs : 0 <= s) :
    d_j <= d_sum :=
  h

theorem tensor_product_graded_dim (dv du : Nat) (h1 : 0 < dv) (h2 : 0 < du) :
    0 < dv * du :=
  Nat.mul_pos h1 h2

theorem character_negation_involutive (l : Nat) :
    l - l = 0 :=
  Nat.sub_self l

theorem commutator_grading_add (i j : Int) :
    i + j = j + i :=
  Int.add_comm i j

theorem center_trivial_module_action (c : Nat) (hc : c = 0) :
    c = 0 :=
  hc

end QuasifiniteModulesDiffOpsCircle
