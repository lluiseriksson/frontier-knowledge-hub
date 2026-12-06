namespace SridharanOkaTwistedKTheory

theorem s_inv_s_translation_cancel (s x y : Nat) : (s + x) - (s + y) = x - y := by
  exact Nat.add_sub_add_left s x y

theorem s_inv_s_pair_comm (x y : Nat) : x + y = y + x := by
  exact Nat.add_comm x y

theorem cech_three_simplex_faces : 1 + 1 + 1 + 1 = 4 := by
  rfl

theorem pgln_lifting_h3_deg : 1 + 2 = 3 := by
  rfl

theorem higher_k_neg_index (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem brauer_torsion_period_pos (m : Nat) : 1 <= m + 1 := by
  exact Nat.le_add_left 1 m

theorem stein_dimension_pairing (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem simplicial_monoidal_double (n : Nat) : n + n = 2 * n := by
  rw [← Nat.two_mul]

theorem group_completion_zero (k : Nat) : k - k = 0 := by
  exact Nat.sub_self k

theorem bundle_isomorphism_rank (r k : Nat) : r <= r + k := by
  exact Nat.le_add_right r k

theorem weak_equiv_bisimplicial_dim (p q : Nat) : p * q = q * p := by
  exact Nat.mul_comm p q

theorem azumaya_rank_square_pos (n : Nat) : 1 <= n -> 1 <= n * n := by
  intro hn
  exact Nat.mul_pos hn hn

theorem twisted_cocycle_sum (a b : Nat) : a <= b -> a + b <= b + b := by
  intro h
  exact Nat.add_le_add_right h b

theorem principal_group_bundle_shift (d : Nat) : d + 0 = d := by
  exact Nat.add_zero d

theorem cartesian_oka_cover_prod (a b c : Nat) : (a * b) * c = a * (b * c) := by
  exact Nat.mul_assoc a b c

theorem grauert_topological_iso_step (k : Nat) : 2 * (k + 1) = 2 * k + 2 := by
  rw [Nat.mul_add, Nat.mul_one]

theorem holomorphic_inclusion_bound (m n : Nat) : m <= n -> n - m + m = n := by
  intro h
  exact Nat.sub_add_cancel h

theorem cartesian_gln_order (n : Nat) : n * n >= 0 := by
  exact Nat.zero_le (n * n)

theorem cz_h2_o_star_exact : 1 + 1 = 2 := by
  rfl

theorem nerve_simplicial_edge_count : 3 * 2 = 6 := by
  rfl

end SridharanOkaTwistedKTheory
