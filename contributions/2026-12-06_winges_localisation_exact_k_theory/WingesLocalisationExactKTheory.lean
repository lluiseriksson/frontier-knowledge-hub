namespace WingesLocalisationExactKTheory

theorem sdot_face_index_swap (i j : Nat) : i < j -> i <= j - 1 := by
  intro h
  exact Nat.le_pred_of_lt h

theorem sdot_face_step_cancel (j : Nat) : 1 <= j -> (j - 1) + 1 = j := by
  intro h
  exact Nat.sub_add_cancel h

theorem exact_seq_rank_add (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem exact_cofibre_fiber_sum (u c q : Nat) : u + q = c -> c - u = q := by
  intro h
  rw [← h, Nat.add_comm u q, Nat.add_sub_cancel]

theorem torsion_subcat_rank_zero (r : Nat) : 0 + r = r := by
  exact Nat.zero_add r

theorem sdot_two_splitting : 1 + 1 = 2 := by
  rfl

theorem staircase_triangle_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem filtering_quotient_step (m k : Nat) : m + k - k = m := by
  exact Nat.add_sub_cancel m k

theorem barwick_heart_grading_shift (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem gabriel_quillen_embed_dim (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem waldhausen_pushout_balance (x y : Nat) : x <= y -> (y - x) + x = y := by
  intro h
  exact Nat.sub_add_cancel h

theorem exact_inf_cat_homotopy_pi (k : Nat) : 1 <= k + 1 := by
  exact Nat.le_add_left 1 k

theorem s_filtering_double_quotient (a b : Nat) : 2 * (a + b) = 2 * a + 2 * b := by
  exact Nat.mul_add 2 a b

theorem connective_k_omega_deloop (n : Nat) : (n + 1) >= 1 := by
  exact Nat.le_add_left 1 n

theorem dwyer_kan_localisation_len (e w : Nat) : e * w = w * e := by
  exact Nat.mul_comm e w

theorem additive_invariant_product (k1 k2 : Nat) : k1 + k2 >= k1 := by
  exact Nat.le_add_right k1 k2

theorem left_filtering_annihilate_zero : 0 * 1 = 0 := by
  rfl

theorem idempotent_completion_rank (n : Nat) : n + n = 2 * n := by
  rw [← Nat.two_mul]

theorem stable_cofibre_split (a b : Nat) : a <= b -> a + b <= b + b := by
  intro h
  exact Nat.add_le_add_right h b

theorem connective_spectrum_zero_sub (k : Nat) : k - k = 0 := by
  exact Nat.sub_self k

end WingesLocalisationExactKTheory
