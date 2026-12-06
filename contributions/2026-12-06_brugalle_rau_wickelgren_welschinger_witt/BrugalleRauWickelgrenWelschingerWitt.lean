namespace BrugalleRauWickelgrenWelschingerWitt

theorem p2_curve_point_count_deg (d : Nat) : 1 <= d -> (3 * d - 1) + 1 = 3 * d := by
  intro h
  have h3 : 1 <= 3 * d := by
    have h3d : 3 <= 3 * d := by simpa using Nat.mul_le_mul_left 3 h
    exact Nat.le_trans (by decide : 1 <= 3) h3d
  exact Nat.sub_add_cancel h3

theorem del_pezzo_six_blowups : 9 - 3 = 6 := by
  rfl

theorem welschinger_tri_step (m : Nat) : (m + 1) - 1 = m := by
  exact Nat.add_sub_cancel m 1

theorem floor_tree_edges_euler (v : Nat) : 1 <= v -> (v - 1) + 1 = v := by
  intro h
  exact Nat.sub_add_cancel h

theorem theta_zero_one_partition (d0 d1 d3 : Nat) : d3 <= d0 - d1 -> (d0 - d1 - d3) + d3 = d0 - d1 := by
  intro h
  exact Nat.sub_add_cancel h

theorem trace_form_pair_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem serre_inv_rank_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem multiquad_deg_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem quadratic_gw_prime_avoid : 2 + 3 = 5 := by
  rfl

theorem unramified_primes_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem real_signature_scale_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem abramovich_bertram_sub_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem dp_picard_rank_le (r : Nat) : 1 <= r + 1 := by
  exact Nat.le_add_left 1 r

theorem conjugation_pairs_bound (s r : Nat) : s <= s + r := by
  exact Nat.le_add_right s r

theorem hyperbolic_plane_zero_add (n : Nat) : n + 0 = n := by
  exact Nat.add_zero n

theorem node_sign_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem genus_zero_codim_le (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem witt_ring_char_diff2 : 1 + 1 = 2 := by
  rfl

theorem blowup_div_step (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem rational_curve_deg_nonneg (d : Nat) : 0 <= d := by
  exact Nat.zero_le d

end BrugalleRauWickelgrenWelschingerWitt
