namespace TricriticalHypergraph

theorem normal_form_equivalence (rho A B : Int) :
    -rho + (1 - rho) * (A * rho + B * (rho * rho)) =
    (A - 1) * rho + (B - A) * (rho * rho) - B * (rho * (rho * rho)) := by
  have hL : -rho + (1 - rho) * (A * rho + B * (rho * rho)) =
      A * rho + -rho + (B * (rho * rho) + -(A * (rho * rho))) + -(B * (rho * (rho * rho))) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.one_mul]
    ac_rfl
  have hR : (A - 1) * rho + (B - A) * (rho * rho) - B * (rho * (rho * rho)) =
      A * rho + -rho + (B * (rho * rho) + -(A * (rho * rho))) + -(B * (rho * (rho * rho))) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.neg_mul, Int.one_mul]
  rw [hL, hR]

theorem tricritical_point_pure_cubic (rho : Int) :
    -rho + (1 - rho) * (1 * rho + 1 * (rho * rho)) = -(rho * (rho * rho)) := by
  rw [normal_form_equivalence]
  simp only [Int.sub_self, Int.zero_mul, Int.zero_add, Int.one_mul, Int.zero_sub]

theorem coeff_balance_identity (A B : Int) :
    (A - 1) + (B - A) + B = 2 * B - 1 := by
  have hL : (A - 1) + (B - A) + B = (B + B) + -1 + (A + -A) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  have hR : 2 * B - 1 = (B + B) + -1 := by
    simp only [Int.sub_eq_add_neg, Int.two_mul]
  rw [hL, hR, Int.add_right_neg, Int.add_zero]

theorem steady_state_factorization (rho a b c : Int) :
    a * rho + b * (rho * rho) - c * (rho * (rho * rho)) =
    rho * (a + b * rho - c * (rho * rho)) := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  ac_rfl

theorem quadratic_discriminant_b2_4ac (a b c : Int) :
    b * b - 4 * a * (-c) = b * b + 4 * a * c := by
  have h : 4 * a * (-c) = -(4 * a * c) := Int.mul_neg (4 * a) c
  rw [h]
  simp only [Int.sub_eq_add_neg, Int.neg_neg]

theorem finite_diff_order_three_linear (d0 d1 d2 d3 : Int) :
    (d3 - d2) - (d2 - d1) + (d2 - 2 * d1 + d0) = d3 - d2 - d1 + d0 := by
  have hL : (d3 - d2) - (d2 - d1) + (d2 - 2 * d1 + d0) =
      d3 + -d2 + -d1 + d0 + ((d2 + -d2) + (d1 + -d1)) := by
    simp only [Int.sub_eq_add_neg, Int.two_mul]
    simp only [Int.neg_add, Int.neg_neg]
    ac_rfl
  have hR : d3 - d2 - d1 + d0 = d3 + -d2 + -d1 + d0 := by
    simp only [Int.sub_eq_add_neg]
  rw [hL, hR]
  simp only [Int.add_right_neg, Int.add_zero]

theorem b_zero_at_pairwise_critical_n4 :
    (4 : Int) - 2 - 2 = 0 := rfl

theorem cubic_damping_positive (c rho : Int) (hc : 0 <= c) (hr : 0 <= rho) :
    0 <= c * (rho * (rho * rho)) :=
  Int.mul_nonneg hc (Int.mul_nonneg hr (Int.mul_nonneg hr hr))

theorem one_minus_rho_unit_interval (rho : Int) (h : rho <= 1) :
    0 <= 1 - rho :=
  Int.sub_nonneg_of_le h

theorem critical_exponent_tricritical_ratio : (1 : Nat) * 3 = 3 := rfl

theorem scaling_prefactor_product (r2 c1 c2 a b : Int) :
    (a * r2) * (c2 * c2) * (b * c1) = (a * b) * r2 * (c1 * (c2 * c2)) := by
  ac_rfl

theorem tricritical_linear_vanish (A : Int) (h : A = 1) :
    A - 1 = 0 := by
  rw [h, Int.sub_self]

theorem tricritical_quad_vanish (A B : Int) (h : A = B) :
    B - A = 0 := by
  rw [h, Int.sub_self]

theorem binomial_third_order_hypergraph_gap (n : Nat) (h : 3 <= n) :
    (n - 3) + 3 = n :=
  Nat.sub_add_cancel h

theorem pairwise_graph_no_three_body : (2 : Nat) - 2 = 0 := rfl

theorem supercritical_drift_nonneg (a rho : Int) (ha : 0 <= a) (hr : 0 <= rho) :
    0 <= a * rho :=
  Int.mul_nonneg ha hr

theorem saddle_node_gap (b2 fourac : Int) (h : fourac <= b2) :
    0 <= b2 - fourac :=
  Int.sub_nonneg_of_le h

theorem system_size_cube_root (n3 n : Nat) (_h : n3 = n * n * n) :
    0 <= n3 := Nat.zero_le n3

theorem pitchfork_symmetry_rho_neg (rho c : Int) :
    c * ((-rho) * ((-rho) * (-rho))) = -(c * (rho * (rho * rho))) := by
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem mean_degree_weight_nonneg (m lam : Int) (hm : 0 <= m) (hl : 0 <= lam) :
    0 <= m * lam :=
  Int.mul_nonneg hm hl

end TricriticalHypergraph
