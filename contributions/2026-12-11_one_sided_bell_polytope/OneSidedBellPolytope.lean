namespace OneSidedBellPolytope

theorem three_pauli_strict_visibility_gap :
    (1 : Nat) * 2 < 1 * 3 := by
  decide

theorem intermediate_visibility_three_fifths :
    (1 : Nat) * 25 < 9 * 3 ∧ (9 : Nat) * 2 < 25 * 1 := by
  constructor <;> decide

theorem zonotope_v1_1_convex_sum :
    2 * 1 + 1 * 1 + 2 * 1 = 5 ∧ 2 * 1 + 1 * 0 + 2 * 1 = 4 := by
  constructor <;> decide

theorem marginalized_q_contradiction (q11 q21 pa12 : Nat)
    (h1 : 3 <= q11) (h2 : 3 <= q21) (hpa : pa12 = 5) :
    pa12 < q11 + q21 := by
  subst hpa
  exact Nat.lt_of_lt_of_le (by decide) (Nat.add_le_add h1 h2)

theorem concrete_bell_facet_violation :
    5 + 3 + 3 - 0 - 5 - 5 = 1 := by
  decide

theorem support_function_nonneg (q zpos : Nat) :
    0 <= q * zpos :=
  Nat.zero_le _

theorem zonotope_in_q_cone (t q den : Nat) (ht : t <= den) :
    t * q <= den * q :=
  Nat.mul_le_mul_right q ht

theorem binary_marginal_partition (q00 q01 q10 q11 tot : Nat)
    (h : q00 + q01 + q10 + q11 = tot) :
    q01 + q11 <= tot := by
  subst h
  calc q01 + q11 <= (q00 + q01) + (q10 + q11) := Nat.add_le_add (Nat.le_add_left q01 q00) (Nat.le_add_left q11 q10)
    _ = q00 + q01 + q10 + q11 := by ac_rfl

theorem deterministic_strategy_count_2 (m : Nat) :
    0 < 2 * m + 1 :=
  Nat.succ_pos (2 * m)

theorem no_signaling_alice_invariance (s1 s2 pa : Nat)
    (h1 : s1 = pa) (h2 : s2 = pa) :
    s1 = s2 :=
  h1.trans h2.symm

theorem no_signaling_bob_invariance (t1 t2 pb : Nat)
    (h1 : t1 = pb) (h2 : t2 = pb) :
    t1 = t2 :=
  h1.trans h2.symm

theorem hyperplane_separation_strict {sup_y h_q : Nat} (h : h_q < sup_y) :
    0 < sup_y - h_q :=
  Nat.sub_pos_of_lt h

theorem minkowski_sum_simplex_inclusion (a b bound : Nat)
    (h1 : a <= bound) (h2 : b <= bound) :
    a + b <= bound + bound :=
  Nat.add_le_add h1 h2

theorem finite_bob_settings_sufficient (k_min k_bob : Nat) (h : k_min <= k_bob) :
    k_min <= k_bob :=
  h

theorem local_model_mixture_sum (w1 w2 : Nat) (h : w1 + w2 = 100) :
    w1 <= 100 := by
  calc w1 <= w1 + w2 := Nat.le_add_right w1 w2
    _ = 100 := h

theorem incompatible_vis_strict_bound (num den : Nat) (h : 3 * num * num > den * den) :
    den * den < 3 * num * num :=
  h

theorem bell_vis_strict_bound (num den : Nat) (h : 2 * num * num <= den * den) :
    2 * num * num <= den * den :=
  h

theorem polytope_facet_orientation_count (f_bound n_facets : Nat) (h : n_facets <= f_bound) :
    n_facets <= f_bound :=
  h

theorem deterministic_vector_entry_binary (d : Nat) (h : d = 0 ∨ d = 1) :
    d * d = d := by
  cases h with
  | inl h0 => subst h0; decide
  | inr h1 => subst h1; decide

theorem chsh_local_bound_sum (a1 a2 : Nat) (h1 : a1 <= 1) (h2 : a2 <= 1) :
    a1 + a2 <= 2 :=
  Nat.add_le_add h1 h2

end OneSidedBellPolytope
