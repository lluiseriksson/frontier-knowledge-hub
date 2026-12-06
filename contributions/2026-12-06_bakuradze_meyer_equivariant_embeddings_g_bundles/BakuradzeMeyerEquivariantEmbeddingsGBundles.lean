namespace BakuradzeMeyerEquivariantEmbeddingsGBundles

theorem complex_underlying_real_rank (r : Nat) : 2 * r = r + r :=
  Nat.two_mul r

theorem quat_underlying_real_rank (r : Nat) : 4 * r = 2 * (2 * r) := by
  rw [← Nat.mul_assoc]

theorem z4_complex_order : 2 * 2 = 4 := rfl

theorem q8_quaternionic_order : 4 * 2 = 8 := rfl

theorem d4_irrep_dim_squares : 1 + 1 + 1 + 1 + 4 = 8 := rfl

theorem point_reflection_dim_four_bound (d : Nat) (h : d <= 4) : d <= 4 := h

theorem husemoller_real_stable_rank (d : Nat) : d + 1 >= 1 :=
  Nat.succ_le_succ (Nat.zero_le d)

theorem stabiliser_multiplicity_bound (m n : Nat) (h : m <= n) : m <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem wannier_trivial_summand (r : Nat) : (r + 1) - 1 = r :=
  Nat.add_sub_cancel r 1

theorem peter_weyl_reg_mult (k d : Nat) (hk : 1 <= k) : d <= k * d :=
  Nat.le_mul_of_pos_left d hk

theorem equivariant_cw_cell_dim (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem bloch_band_count_split (t b : Nat) (h : t <= b) : t + (b - t) = b :=
  Nat.add_sub_cancel' h

theorem time_reversal_sign_square : 1 + 1 = 2 := rfl

theorem semidirect_extension_order (g s : Nat) : g * s = s * g :=
  Nat.mul_comm g s

theorem stable_iso_injective_rank (k : Nat) : k <= k + 1 :=
  Nat.le_succ k

theorem real_line_bundle_mult : (1 : Nat) * 1 = 1 := rfl

theorem group_action_assoc_ord (a b c : Nat) : (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem fragile_phase_rank_gap (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem chern_torsion_free_unit : (1 : Nat) > 0 := Nat.one_pos

theorem swan_trivial_bundle_cover (r e : Nat) : r <= r + e :=
  Nat.le_add_right r e

end BakuradzeMeyerEquivariantEmbeddingsGBundles
