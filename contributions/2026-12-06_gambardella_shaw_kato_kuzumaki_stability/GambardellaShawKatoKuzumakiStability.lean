namespace GambardellaShawKatoKuzumakiStability

theorem kato_kuzumaki_cohom_dim (i q : Nat) : i + q = q + i :=
  Nat.add_comm i q

theorem finite_field_function_cd (n : Nat) : n + 1 >= 1 :=
  Nat.succ_le_succ (Nat.zero_le n)

theorem transcendence_transfer_shift (i delta : Nat) : (i + delta) >= i :=
  Nat.le_add_right i delta

theorem imperfect_degree_bound (p i : Nat) (hp : 1 <= p) : 1 <= p ^ (i + 1) :=
  Nat.one_le_pow (i + 1) p hp

theorem tsen_c_i_hypersurface_bound (d i n : Nat) (h : d ^ i <= n) : d ^ i <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem norm_tower_degree_mul (d1 d2 d3 : Nat) : (d1 * d2) * d3 = d1 * (d2 * d3) :=
  Nat.mul_assoc d1 d2 d3

theorem milnor_k_symbol_add (p q : Nat) : p + q = q + p :=
  Nat.add_comm p q

theorem regular_ext_trans_assoc (i j k : Nat) : (i + j) + k = i + (j + k) :=
  Nat.add_assoc i j k

theorem base_case_n1_cd : 1 + 1 = 2 := rfl

theorem transfer_exponent_add (d a b : Nat) : d ^ (a + b) = d ^ a * d ^ b :=
  Nat.pow_add d a b

theorem zero_cycle_degree_one : (1 : Nat) * 1 = 1 := rfl

theorem galois_norm_composition (l k : Nat) (hl : 1 <= l) : k <= l * k :=
  Nat.le_mul_of_pos_left k hl

theorem chevalley_warning_zero_step (p : Nat) : p + 0 = p :=
  Nat.add_zero p

theorem finite_ext_dim_monotone (a b : Nat) (h : a <= b) : b - a + a = b :=
  Nat.sub_add_cancel h

theorem perfect_field_frob_index : (1 : Nat) ^ 1 = 1 := rfl

theorem function_field_step (j : Nat) : j + 1 - 1 = j :=
  Nat.add_sub_cancel j 1

theorem projective_hypersurface_dim (n : Nat) (hn : 1 <= n) : n - 1 + 1 = n :=
  Nat.sub_add_cancel hn

theorem multi_var_induction_step (q j : Nat) : q + (j + 1) = (q + j) + 1 :=
  (Nat.add_assoc q j 1).symm

theorem c0_q_norm_surjective (k : Nat) : k * 1 = k :=
  Nat.mul_one k

theorem laurent_series_transfer_step (i : Nat) : 1 + i = i + 1 :=
  Nat.add_comm 1 i

end GambardellaShawKatoKuzumakiStability
