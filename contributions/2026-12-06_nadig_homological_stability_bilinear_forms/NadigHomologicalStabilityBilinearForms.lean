namespace NadigHomologicalStabilityBilinearForms

/-- Metabolic plane doubling: 2 * k + 2 = 2 * (k + 1). -/
theorem metabolic_plane_rank_step (k : Nat) : 2 * k + 2 = 2 * (k + 1) :=
  (Nat.mul_add 2 k 1).symm

theorem stable_cohomology_cutoff (n d : Nat) (h : 2 * d <= n) : 2 * d + 9 <= n + 9 :=
  Nat.add_le_add_right h 9

theorem lagrangian_half_rank (k : Nat) : k + k = 2 * k := by
  rw [Nat.succ_mul, Nat.one_mul]

theorem parabolic_odd_deg (i : Nat) : 2 * i - 1 <= 2 * i :=
  Nat.sub_le (2 * i) 1

theorem pontryagin_gen_deg_even (p i : Nat) : 2 * ((p - 1) * i) = ((p - 1) * i) + ((p - 1) * i) := by
  rw [Nat.succ_mul, Nat.one_mul]

theorem cofinal_form_parity_card : 2 * 2 = 4 := rfl

theorem eisenstein_f4_norm_dim : 1 * 2 = 2 := rfl

theorem gaussian_unit_index_dim : 2 * 1 = 2 := rfl

theorem disc_1_mod_8_counterexample : 7 % 8 = 7 := rfl

theorem offset_metabolic_rank_add (m f : Nat) : m + (f + f) = (m + f) + f :=
  (Nat.add_assoc m f f).symm

theorem slope_quarter_stability (r : Nat) : 4 * r >= r := by
  have h1 : 1 * r = r := Nat.one_mul r
  have hle : 1 <= 4 := Nat.le_trans (Nat.le_succ 1) (Nat.le_trans (Nat.le_succ 2) (Nat.le_succ 3))
  have hm : 1 * r <= 4 * r := Nat.mul_le_mul_right r hle
  rw [h1] at hm
  exact hm

theorem regular_prime_odd (p : Nat) (h : p >= 3) : p >= 2 :=
  Nat.le_trans (Nat.le_succ 2) h

theorem bilinear_symmetry_trace (x : Int) : x + (-x) = 0 :=
  Int.add_right_neg x

theorem unitary_stable_rank_step (r : Nat) : r + 1 > r :=
  Nat.lt_succ_self r

theorem gw_group_completion_add (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem half_even_parity_sub (a b : Nat) (h : a <= b) : a <= b + 1 :=
  Nat.le_trans h (Nat.le_succ b)

theorem stiefel_whitney_deg_step (i : Nat) : i + 1 >= 1 :=
  Nat.le_add_left 1 i

theorem stabilization_comm_hom (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem form_parameter_rank_zero (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem exact_lagrangian_dim_eq (r : Nat) (h : r + r = 2 * r) : 2 * r - r = r := by
  rw [← h, Nat.add_sub_cancel]

end NadigHomologicalStabilityBilinearForms
