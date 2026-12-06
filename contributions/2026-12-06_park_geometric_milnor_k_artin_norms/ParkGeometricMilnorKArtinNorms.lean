namespace ParkGeometricMilnorKArtinNorms

theorem truncation_depth_pos (m : Nat) : 1 <= m + 1 :=
  Nat.succ_le_succ (Nat.zero_le m)

theorem relative_order_upper_bound (r m : Nat) (h : r <= m + 1) : r <= m + 1 := h

theorem filtration_vanishing_monotone (r1 r2 m : Nat) (h12 : r1 <= r2) (h2m : r2 <= m + 1) :
    r1 <= m + 1 :=
  Nat.le_trans h12 h2m

theorem norm_degree_multiplicative (d1 d2 d3 : Nat) :
    (d1 * d2) * d3 = d1 * (d2 * d3) :=
  Nat.mul_assoc d1 d2 d3

theorem inseparable_p_power_order (r p : Nat) (hp : 1 <= p) : r <= r * p :=
  Nat.le_mul_of_pos_right r hp

theorem artin_ring_vector_dim (d m : Nat) (hd : 1 <= d) : m + 1 <= d * (m + 1) :=
  Nat.le_mul_of_pos_left (m + 1) hd

theorem cubical_dimension_shift (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem double_face_codim (n : Nat) (hn : 2 <= n) : n - 2 + 2 = n :=
  Nat.sub_add_cancel hn

theorem relative_milnor_exact_rank (m : Nat) : m + 1 - 1 = m :=
  Nat.add_sub_cancel m 1

theorem frobenius_exponent_tower (e1 e2 : Nat) : (e1 + e2) - e1 = e2 := by
  rw [Nat.add_comm e1 e2]
  exact Nat.add_sub_cancel e2 e1

theorem extension_trace_preservation (a b d : Nat) (hab : a <= b) : a * d <= b * d :=
  Nat.mul_le_mul_right d hab

theorem chow_cycle_codim_match (q n : Nat) (hq : q = n) : q + 1 = n + 1 := by
  rw [hq]

theorem henselian_dim_one_depth (k : Nat) : k + 1 >= 1 :=
  Nat.succ_le_succ (Nat.zero_le k)

theorem norm_product_length_sum (l1 l2 : Nat) : l1 + l2 = l2 + l1 :=
  Nat.add_comm l1 l2

theorem ideal_power_containment (a b c : Nat) (ha : a <= b) : a + c <= b + c :=
  Nat.add_le_add_right ha c

theorem mod_tm_truncation_add (m k : Nat) : (m + 1) + k = m + (k + 1) := by
  rw [Nat.add_assoc, Nat.add_comm 1 k]

theorem splitting_rank_r1 (m : Nat) : 1 + m = m + 1 :=
  Nat.add_comm 1 m

theorem vanishing_order_lower (r1 r2 : Nat) : r1 <= r1 + r2 :=
  Nat.le_add_right r1 r2

theorem artin_embedding_dim_one_length (m : Nat) : m + 1 = 1 + m :=
  Nat.add_comm m 1

theorem btk_tower_norm_comm (d1 d2 : Nat) : d1 * d2 = d2 * d1 :=
  Nat.mul_comm d1 d2

end ParkGeometricMilnorKArtinNorms
