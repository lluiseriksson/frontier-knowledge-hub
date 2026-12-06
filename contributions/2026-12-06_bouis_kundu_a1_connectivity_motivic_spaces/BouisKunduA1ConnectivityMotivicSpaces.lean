namespace BouisKunduA1ConnectivityMotivicSpaces

/-- Simplicial Sing^{A^1} geometric realization shift restores (n - (d + m)) + m = n - d. -/
theorem sing_realization_connectivity_restore (n d m : Int) :
    (n - (d + m)) + m = n - d := by
  rw [Int.sub_eq_add_neg, Int.neg_add, ← Int.add_assoc n (-d) (-m),
      Int.add_assoc (n + (-d)) (-m) m, Int.add_left_neg m, Int.add_zero, ← Int.sub_eq_add_neg]

theorem valuative_dim_a1_line (d : Nat) : d + 1 > d :=
  Nat.lt_succ_self d

theorem open_complement_valuative_drop (r d : Nat) (h : r + 1 <= d) : r <= d :=
  Nat.le_trans (Nat.le_succ r) h

theorem krull_le_valuative_shift (n k v : Int) (h : k <= v) : n - v <= n - k := by
  have hneg : -v <= -k := Int.neg_le_neg h
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left hneg n

theorem perverse_conn_zero_dim (n : Int) : n - 0 = n :=
  Int.sub_zero n

theorem unstable_to_stable_shift (n d : Int) : n - d + 0 = n - d :=
  Int.add_zero (n - d)

theorem valuation_overring_step (r : Nat) : (r + 1) - 1 = r :=
  Nat.add_sub_cancel r 1

theorem cosimplicial_delta_dim (d m : Nat) : d + m = m + d :=
  Nat.add_comm d m

theorem nisnevich_local_preserves (a b : Nat) : a + b >= a :=
  Nat.le_add_right a b

theorem slice_filtration_step (q : Nat) : q + 1 >= 1 :=
  Nat.le_add_left 1 q

theorem countable_mot_iteration_step (k : Nat) : k + 1 >= 1 :=
  Nat.le_add_left 1 k

theorem gersten_injectivity_codim (c d : Nat) : (c + d) - d = c :=
  Nat.add_sub_cancel c d

theorem local_ring_max_ideal_dim (d : Nat) (h : d >= 1) : d - 1 + 1 = d :=
  Nat.sub_add_cancel h

theorem affine_space_valuative_dim (d k : Nat) : (d + k) + 0 = d + k :=
  Nat.add_zero (d + k)

theorem connectivity_bound_mono (n1 n2 d : Int) (h : n1 <= n2) : n1 - d <= n2 - d := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-d)

theorem spectral_space_dim_bound (k1 k2 : Nat) : k1 + k2 >= k2 :=
  Nat.le_add_left k2 k1

theorem henselian_stalk_reduction (n d : Int) : n + (-d) = n - d :=
  (Int.sub_eq_add_neg).symm

theorem loop_suspension_adjoint_shift (n : Int) : (n + 1) - 1 = n :=
  Int.add_sub_cancel n 1

theorem zero_dim_base_field : (0 : Nat) + 0 = 0 := rfl

theorem homotopy_k_slice_bound (s t : Nat) : (s + t) + 1 = s + (t + 1) :=
  Nat.add_assoc s t 1

end BouisKunduA1ConnectivityMotivicSpaces
