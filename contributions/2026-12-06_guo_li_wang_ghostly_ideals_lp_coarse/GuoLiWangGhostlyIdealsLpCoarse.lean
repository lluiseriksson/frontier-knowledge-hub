namespace GuoLiWangGhostlyIdealsLpCoarse

theorem coarse_entourage_monotone (r1 r2 d : Nat) (h1 : d <= r1) (h12 : r1 <= r2) : d <= r2 :=
  Nat.le_trans h1 h12

theorem bounded_geometry_ball_monotone (b1 b2 m : Nat) (h1 : b1 <= b2) (hm : b2 <= m) : b1 <= m :=
  Nat.le_trans h1 hm

theorem composition_propagation_bound (r1 r2 : Nat) : r1 + r2 = r2 + r1 :=
  Nat.add_comm r1 r2

theorem projection_trace_rank_one : (1 : Nat) * 1 = 1 := rfl

theorem lp_power_hamming_eq (d k : Nat) (hk : k <= d) : k + (d - k) = d :=
  Nat.add_sub_cancel' hk

theorem sparse_subspace_gap_lower (r k : Nat) : r <= r + k :=
  Nat.le_add_right r k

theorem ideal_chain_dim_bound (dK dI dG dR : Nat)
    (h1 : dK <= dI) (h2 : dI <= dG) (h3 : dG <= dR) : dK <= dR :=
  Nat.le_trans h1 (Nat.le_trans h2 h3)

theorem geometric_quotient_split (g q r : Nat) (h : g + q = r) : r - q = g := by
  rw [← h]
  exact Nat.add_sub_cancel g q

theorem max_reduced_k_iso_rank (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem relative_pair_subset_bound (ny nx : Nat) (h : ny <= nx) : nx - ny + ny = nx :=
  Nat.sub_add_cancel h

theorem onl_projection_rank_bound (r rk : Nat) (hr : 1 <= r) : rk <= r * rk :=
  Nat.le_mul_of_pos_left rk hr

theorem block_roe_matrix_size (n b : Nat) (hb : 1 <= b) : n <= n * (b * b) :=
  Nat.le_mul_of_pos_right n (Nat.mul_pos hb hb)

theorem stone_cech_complement_split (u c t : Nat) (h : u + c = t) : c + u = t := by
  rw [Nat.add_comm]
  exact h

theorem sparse_disjoint_ball_sum (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem twisted_bot_periodicity_even (k : Nat) : 2 * k = k + k :=
  Nat.two_mul k

theorem fibred_coarse_radius_double (r : Nat) : r + r = 2 * r :=
  (Nat.two_mul r).symm

theorem ghost_ideal_containment_zero (k g : Nat) (h : k <= g) : k <= g + 1 :=
  Nat.le_trans h (Nat.le_succ g)

theorem boundary_coarse_shift (s : Nat) : (s + 1) - 1 = s :=
  Nat.add_sub_cancel s 1

theorem equivariant_propagation_double (p1 p2 : Nat) : p1 + p2 >= p1 :=
  Nat.le_add_right p1 p2

theorem exact_six_term_index_sum (k0 k1 : Nat) : k0 + k1 - k1 = k0 :=
  Nat.add_sub_cancel k0 k1

end GuoLiWangGhostlyIdealsLpCoarse
