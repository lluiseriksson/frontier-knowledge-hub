namespace MeyerTopologicalInsulatorsBlochBundles

theorem occupied_unoccupied_bands (occ unocc k : Nat) (h : occ + unocc = k) : k - occ = unocc := by
  rw [← h, Nat.add_comm occ unocc]
  exact Nat.add_sub_cancel unocc occ

theorem half_space_boundary_dim (d : Nat) (hd : 1 <= d) : (d - 1) + 1 = d :=
  Nat.sub_add_cancel hd

theorem toeplitz_edge_defect_one : (1 : Nat) + 0 = 1 := rfl

theorem torus_k0_rank_pos (d : Nat) : 1 <= 2 ^ (d - 1) :=
  Nat.one_le_pow (d - 1) 2 (by decide : 1 <= 2)

theorem torus_total_betti_split (d : Nat) (hd : 1 <= d) : 2 ^ (d - 1) + 2 ^ (d - 1) = 2 ^ d := by
  rw [← Nat.two_mul, Nat.mul_comm, ← Nat.pow_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel hd]

theorem bloch_fiber_projection_bound (r k : Nat) (h : r <= k) : r <= k + 1 :=
  Nat.le_trans h (Nat.le_succ k)

theorem fermi_involution_square : 2 * 1 = 2 := rfl

theorem translation_shift_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem boundary_index_map_step (n : Nat) : n + 1 - 1 = n :=
  Nat.add_sub_cancel n 1

theorem wannier_localization_rank (r : Nat) : r * 1 = r :=
  Nat.mul_one r

theorem chern_band_product (a b : Nat) (hb : 1 <= b) : a <= a * b :=
  Nat.le_mul_of_pos_right a hb

theorem Brillouin_torus_comm (d1 d2 : Nat) : d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem bulk_gap_margin_pos : (2 : Nat) > 0 := Nat.zero_lt_succ 1

theorem compact_ideal_kernel (k t : Nat) (h : k <= t) : k + (t - k) = t :=
  Nat.add_sub_cancel' h

theorem finite_range_hamiltonian_bound (r : Nat) : r <= r + 2 :=
  Nat.le_trans (Nat.le_succ r) (Nat.le_succ (r + 1))

theorem real_symmetry_double (d : Nat) : d + d = 2 * d :=
  (Nat.two_mul d).symm

theorem matrix_algebra_tensor (m n : Nat) : m * n = n * m :=
  Nat.mul_comm m n

theorem z2_invariant_order : 1 + 1 = 2 := rfl

theorem conducting_edge_mode_pos (k : Nat) (hk : 1 <= k) : 1 <= k * k :=
  Nat.mul_pos hk hk

theorem stable_trivial_add_zero (n : Nat) : n + 0 = n :=
  Nat.add_zero n

end MeyerTopologicalInsulatorsBlochBundles
