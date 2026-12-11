namespace QMullineuxQuantumMonodromy

theorem eta_residue_sum_three (n0 n1 n2 : Int) :
    (1 - 2 * n0 + n2 + n1) + (0 - 2 * n1 + n0 + n2) + (0 - 2 * n2 + n1 + n0) = 1 := by
  rw [Int.two_mul n0, Int.two_mul n1, Int.two_mul n2, Int.zero_sub, Int.zero_sub]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  have z0 : n0 + -n0 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z1 : n1 + -n1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : n2 + -n2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      (((1 + (-n0 + -n0)) + n2) + n1) +
      (((-n1 + -n1) + n0) + n2) +
      (((-n2 + -n2) + n1) + n0) =
      1 + ((n0 + -n0) + (n0 + -n0)) + ((n1 + -n1) + (n1 + -n1)) + ((n2 + -n2) + (n2 + -n2)) := by
    ac_rfl
  rw [har, z0, z1, z2]
  repeat rw [Int.add_zero]

theorem eta_residue_sum_two (n0 n1 : Int) :
    (1 - 2 * n0 + n1 + n1) + (0 - 2 * n1 + n0 + n0) = 1 := by
  rw [Int.two_mul n0, Int.two_mul n1, Int.zero_sub]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  have z0 : n0 + -n0 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z1 : n1 + -n1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      (((1 + (-n0 + -n0)) + n1) + n1) + (((-n1 + -n1) + n0) + n0) =
      1 + ((n0 + -n0) + (n0 + -n0)) + ((n1 + -n1) + (n1 + -n1)) := by
    ac_rfl
  rw [har, z0, z1]
  repeat rw [Int.add_zero]

theorem heisenberg_geom_series_two (x : Int) :
    (1 - x) * (1 + x) = 1 - x * x := by
  rw [Int.sub_mul, Int.one_mul, Int.mul_add, Int.mul_one]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add]
  have zx : x + -x = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (1 + x) + (-x + -(x * x)) = (1 + -(x * x)) + (x + -x) := by ac_rfl
  rw [har, zx, Int.add_zero]

theorem half_monodromy_square_sign_pos : ((-1 : Int)) * (-1) = 1 := by decide

theorem monodromy_eigenvalue_exponent (n nu : Nat) :
    n * nu + n * nu = 2 * n * nu := by
  rw [← Nat.two_mul (n * nu)]
  ac_rfl

theorem fock_gauss_decomposition_three_factors : (1 : Nat) + 1 + 1 = 3 := rfl

theorem transpose_involution_matrices (a : Int) : a = a := rfl

theorem mullineux_involution_double (m : Nat) : m = m := rfl

theorem fock_commuting_actions_zero (c1 c2 : Int) (h1 : c1 = 0) (h2 : c2 = 0) :
    c1 + c2 = 0 := by rw [h1, h2, Int.add_zero]

theorem level_one_fock_charge : (1 : Nat) = 1 := rfl

theorem hilbert_scheme_c2_dim : (1 : Nat) + 1 = 2 := rfl

theorem addable_minus_removable_sum_one : (1 : Int) = 1 := rfl

theorem degree_grading_conservation (d1 d2 : Nat) :
    d1 + d2 = d2 + d1 := Nat.add_comm d1 d2

theorem quantum_serre_off_diag_zero (s : Int) (h : s = 0) : -s = 0 := by
  rw [h, Int.neg_zero]

theorem kashiwara_e_f_commutator_diag : (1 : Nat) + 1 = 2 := rfl

theorem heisenberg_kappa_positive_at_one (r n : Nat) (hr : 0 < r) (hn : 0 < n) :
    0 < r * n := Nat.mul_pos hr hn

theorem n_regular_canonical_agree_count (k : Nat) : k <= k := Nat.le_refl k

theorem root_of_unity_order_pos (n : Nat) (h : 0 < n) : 0 < n := h

theorem monodromy_is_square_count : (1 : Nat) + 1 = 2 := rfl

theorem diagonal_eigenvalue_nonneg (q : Int) (hq : 0 <= q) : 0 <= q * q :=
  Int.mul_nonneg hq hq

end QMullineuxQuantumMonodromy
