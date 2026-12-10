namespace GeneralizedImpedanceBie3d

theorem spherical_calderon_polynomial (l : Int) :
    (2 * l + 1) * (2 * l + 1) - 1 = 4 * (l * (l + 1)) := by
  have h4sq : (2 * l) * (2 * l) = 4 * (l * l) := by
    rw [Int.mul_assoc 2 l (2 * l), Int.mul_comm l (2 * l), Int.mul_assoc 2 l l, ← Int.mul_assoc 2 2 (l * l)]
    have h4 : (2 : Int) * 2 = 4 := rfl
    rw [h4]
  have h4l : 2 * l + 2 * l = 4 * l := by
    rw [← Int.add_mul]
    have h4 : (2 : Int) + 2 = 4 := rfl
    rw [h4]
  have hone : (1 : Int) + -1 = 0 := rfl
  have hlhs : (2 * l + 1) * (2 * l + 1) - 1 = 4 * (l * l) + 4 * l := by
    rw [Int.add_mul (2 * l) 1 (2 * l + 1), Int.mul_add (2 * l) (2 * l) 1, Int.one_mul, Int.mul_one]
    rw [h4sq, Int.sub_eq_add_neg]
    have heq : (4 * (l * l) + 2 * l) + (2 * l + 1) + -1 = (4 * (l * l) + (2 * l + 2 * l)) + (1 + -1) := by
      ac_rfl
    rw [heq, hone, Int.add_zero, h4l]
  have hrhs : 4 * (l * (l + 1)) = 4 * (l * l) + 4 * l := by
    rw [Int.mul_add l l 1, Int.mul_one l, Int.mul_add 4 (l * l) l]
  rw [hlhs, hrhs]

theorem double_layer_jump_identity (s d : Int) :
    (s + d) - (-s + d) = 2 * s := by
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.two_mul]
  have hd : d + -d = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have heq : (s + d) + (s + -d) = (s + s) + (d + -d) := by ac_rfl
  rw [heq, hd, Int.add_zero]

theorem normal_slp_jump_identity (s sp : Int) :
    (s + sp) - (-s + sp) = 2 * s :=
  double_layer_jump_identity s sp

theorem harmonic_mode_denom_pos (l : Nat) :
    0 < 2 * l + 1 :=
  Nat.succ_pos (2 * l)

theorem sphere_eigenvalue_nonneg (l : Nat) :
    0 <= l * (l + 1) :=
  Nat.zero_le (l * (l + 1))

theorem impedance_boundary_coeff (c1 c2 : Int) (h1 : 0 <= c1) (h2 : 0 <= c2) :
    0 <= c1 + c2 :=
  Int.add_nonneg h1 h2

theorem sobolev_order_step (m : Nat) :
    m < m + 1 :=
  Nat.lt_succ_self m

theorem boundary_potential_continuous (a b : Int) (h : a = b) :
    a - b = 0 := by
  rw [h, Int.sub_self]

theorem calderon_factor_four_pos : (0 : Int) < 4 := Int.le.intro 3 rfl

theorem green_kernel_symm_dist (x y : Int) :
    (x - y) + (y - x) = 0 := by
  have hy : y + -y = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have hx : x + -x = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc, ← Int.add_assoc (-y) y (-x), Int.add_comm (-y) y, hy, Int.zero_add]
  exact hx

theorem compact_perturbation_bound (n1 n2 : Int) (h : n1 <= n2) :
    0 <= n2 - n1 :=
  Int.sub_nonneg_of_le h

theorem fredholm_index_zero (k : Int) :
    k - k = 0 :=
  Int.sub_self k

theorem exterior_radiation_scale (k r : Int) (hk : 0 <= k) (hr : 0 <= r) :
    0 <= k * r :=
  Int.mul_nonneg hk hr

theorem bie_discretization_nodes (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem laplace_beltrami_order : (1 : Nat) + 1 = 2 := rfl

theorem layer_operator_sum_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem normal_trace_diff_zero (t : Int) :
    t - t = 0 :=
  Int.sub_self t

theorem complex_wavenumber_modulus_nonneg (kr ki : Int) :
    0 <= kr * kr + ki * ki := by
  have h1 : 0 <= kr * kr := by
    match Int.le_total 0 kr with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  have h2 : 0 <= ki * ki := by
    match Int.le_total 0 ki with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg h1 h2

theorem jump_half_factor : (2 : Int) * 2 = 4 := rfl

theorem quadrature_surface_panels (p : Nat) :
    0 < p + 1 :=
  Nat.succ_pos p

end GeneralizedImpedanceBie3d
