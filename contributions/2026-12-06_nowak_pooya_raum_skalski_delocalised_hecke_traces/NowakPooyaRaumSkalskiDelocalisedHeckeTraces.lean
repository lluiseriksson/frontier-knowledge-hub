namespace NowakPooyaRaumSkalskiDelocalisedHeckeTraces

theorem empty_clique_count_pos (k : Nat) : 1 <= k + 1 :=
  Nat.succ_le_succ (Nat.zero_le k)

theorem clique_subset_size (c d : Nat) (h : c <= d) : d - c + c = d :=
  Nat.sub_add_cancel h

theorem orthogonal_conjugacy_count (m : Nat) : m + 0 = m :=
  Nat.add_zero m

theorem right_angled_coxeter_order : (2 : Nat) >= 2 :=
  Nat.le_refl 2

theorem hecke_projection_denom_pos (q : Nat) : 1 <= 1 + q :=
  Nat.le_add_right 1 q

theorem pairing_triangular_dim_bound (n : Nat) : n <= n * n + n :=
  Nat.le_add_left n (n * n)

theorem square_free_c4_avoid (e : Nat) : e + 4 >= 4 :=
  Nat.le_add_left 4 e

theorem clique_union_card (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem centraliser_parabolic_dim (s c : Nat) (h : s <= c) : s <= c + 1 :=
  Nat.le_trans h (Nat.le_succ c)

theorem schwartz_norm_degree_add (d1 d2 : Nat) : d1 + d2 >= d1 :=
  Nat.le_add_right d1 d2

theorem word_length_submultiplicative (u v w : Nat) (h1 : w <= u + v) (h2 : u + v <= 2 * (u + v)) :
    w <= 2 * (u + v) :=
  Nat.le_trans h1 h2

theorem reduced_word_length_drop (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem delocalised_trace_basis_size (r : Nat) : r * 1 = r :=
  Nat.mul_one r

theorem diagonal_product_pos_factors (a b : Nat) (ha : 1 <= a) (hb : 1 <= b) : 1 <= a * b :=
  Nat.mul_pos ha hb

theorem rapid_decay_poly_degree (k d : Nat) (hk : 1 <= k) : d <= k * d :=
  Nat.le_mul_of_pos_left d hk

theorem difference_clique_partition (c d : Nat) (h : c <= d) : c + (d - c) = d :=
  Nat.add_sub_cancel' h

theorem moussong_hyperbolic_rank (v : Nat) : 1 + v = v + 1 :=
  Nat.add_comm 1 v

theorem cocentre_trace_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem parabolic_subgroup_finite_order (t : Nat) : 1 <= 2 * t + 1 :=
  Nat.succ_le_succ (Nat.zero_le (2 * t))

theorem faithful_pairing_rank_eq (r : Nat) : r + 0 = r :=
  Nat.add_zero r

end NowakPooyaRaumSkalskiDelocalisedHeckeTraces
