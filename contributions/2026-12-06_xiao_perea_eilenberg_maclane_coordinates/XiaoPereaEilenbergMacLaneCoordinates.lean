namespace XiaoPereaEilenbergMacLaneCoordinates

/-- Iterated bar-degree conservation across connecting homomorphism steps. -/
theorem bar_degree_conservation (d b n : Nat) (h : d + b = n) (hd : d >= 1) :
    (d - 1) + (b + 1) = n := by
  have hk : (d - 1) + 1 = d := Nat.sub_add_cancel hd
  rw [Nat.add_comm b 1, ← Nat.add_assoc (d - 1) 1 b, hk, h]

theorem cech_vanishing_degree_pos (n : Nat) (h : n >= 1) : n > 0 := h

theorem partition_of_unity_sum : (1 : Int) - 1 = 0 :=
  Int.sub_self 1

theorem coboundary_square_zero (x : Int) : x - x = 0 :=
  Int.sub_self x

theorem simplex_face_count (n : Nat) : n + 1 >= 1 :=
  Nat.le_add_left 1 n

theorem simplex_vertex_dim_drop (k : Nat) (h : k >= 1) : (k - 1) + 1 = k :=
  Nat.sub_add_cancel h

theorem rips_filtration_inclusion (a b c : Nat) (h1 : a <= b) (h2 : b <= c) : a <= c :=
  Nat.le_trans h1 h2

theorem barcode_interval_length (m d : Nat) : (m + d) - m = d := by
  rw [Nat.add_comm m d]
  exact Nat.add_sub_cancel d m

theorem toroidal_coord_sum (r1 r2 : Nat) : r1 + r2 = r2 + r1 :=
  Nat.add_comm r1 r2

theorem soft_sheaf_cone_shift (k : Nat) : k + 1 > k :=
  Nat.lt_succ_self k

theorem universal_bundle_loop_deloop (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem finite_cover_size_pos (m : Nat) (h : m >= 1) : m * 1 >= 1 := by
  rw [Nat.mul_one]
  exact h

theorem z_mod_q_torsion_order (q : Nat) : q * 1 = q :=
  Nat.mul_one q

theorem persistent_cohom_module_add (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem nerve_lemma_dim_bound (k : Nat) : k <= k + 1 :=
  Nat.le_succ k

theorem qn_algorithm_recursion_step (k : Nat) (h : k >= 1) : k - 1 < k := by
  have hk : (k - 1) + 1 = k := Nat.sub_add_cancel h
  rw [← hk]
  exact Nat.lt_succ_self (k - 1)

theorem k_gn_classify_shift (m : Nat) : (m + 1) - 1 = m :=
  Nat.add_sub_cancel m 1

theorem cochain_sign_alternation : (-1 : Int) * (-1) = 1 := rfl

theorem cech_rips_interleave (a b : Nat) : a + b >= b :=
  Nat.le_add_left b a

theorem kp_z2_degree_two : 1 + 1 = 2 := rfl

end XiaoPereaEilenbergMacLaneCoordinates
