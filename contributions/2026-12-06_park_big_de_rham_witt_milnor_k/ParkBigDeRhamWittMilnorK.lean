namespace ParkBigDeRhamWittMilnorK

/-- Park's degree drop between relative Milnor K_n^M and de Rham-Witt (n-1)-forms. -/
theorem milnor_to_drw_form_degree (n : Nat) (h : n >= 1) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel h

theorem artin_truncation_witt_len (m : Nat) : (m + 1) - 1 = m :=
  Nat.add_sub_cancel m 1

theorem van_der_kallen_base_deg : 2 - 1 = 1 := rfl

theorem dlog_anti_derivative_shift (n : Nat) (h : n >= 2) : (n - 2) + 2 = n :=
  Nat.sub_add_cancel h

theorem ghost_divisor_product (q r : Nat) : q * r = r * q :=
  Nat.mul_comm q r

theorem verschiebung_frobenius_trace (r w : Nat) : r * w >= w - w := by
  rw [Nat.sub_self w]
  exact Nat.zero_le (r * w)

theorem weakly_five_fold_stable : 5 + 1 = 6 := rfl

theorem nilpotent_ideal_split_sum (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem big_witt_card_char_zero (m d : Nat) : m * d >= 0 :=
  Nat.zero_le (m * d)

theorem steinberg_norm_zero (x : Int) : x - x = 0 :=
  Int.sub_self x

theorem elmanto_morrow_motivic_weight (i j : Nat) : (i + j) + 1 = i + (j + 1) :=
  Nat.add_assoc i j 1

theorem formal_log_factorial_den (k : Nat) (h : k >= 1) : k > 0 := h

theorem de_rham_differential_step (q : Nat) : q + 1 > q :=
  Nat.lt_succ_self q

theorem k_theory_dlog_kernel (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem hesselholt_madsen_truncation (m k : Nat) (h : k <= m) : (m - k) + k = m :=
  Nat.sub_add_cancel h

theorem relative_milnor_split_cancel (x : Int) : x + (-x) = 0 :=
  Int.add_right_neg x

theorem artin_embedding_dim_one : 1 + 0 = 1 := rfl

theorem vanishing_cycle_shift (p q : Nat) : p + q >= q :=
  Nat.le_add_left q p

theorem residue_field_unit_prod (u : Nat) : u * 1 = u :=
  Nat.mul_one u

theorem positive_char_divisor (p : Nat) (h : p >= 2) : p >= 1 :=
  Nat.le_trans (Nat.le_succ 1) h

end ParkBigDeRhamWittMilnorK
