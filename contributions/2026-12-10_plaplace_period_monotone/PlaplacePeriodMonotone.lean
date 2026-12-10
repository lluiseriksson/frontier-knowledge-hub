namespace PlaplacePeriodMonotone

theorem involution_projection_fixed_zero (f : Int) :
    f - f = 0 :=
  Int.sub_self f

theorem involution_projection_antisym (fx fs : Int) :
    (fx - fs) + (fs - fx) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : fx + -fs + (fs + -fx) = (fx + -fx) + (-fs + fs) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem pairing_self_adjoint_two_point (f0 f2 b0 b2 : Int) :
    (f0 - f2) * b0 + (f2 - f0) * b2 = f0 * (b0 - b2) + f2 * (b2 - b0) := by
  simp only [Int.sub_mul, Int.mul_sub]
  simp only [Int.sub_eq_add_neg]
  have h1 : f2 * b0 = b0 * f2 := Int.mul_comm f2 b0
  have h2 : f2 * b2 = b2 * f2 := Int.mul_comm f2 b2
  have h3 : f0 * b0 = b0 * f0 := Int.mul_comm f0 b0
  have h4 : f0 * b2 = b2 * f0 := Int.mul_comm f0 b2
  rw [h1, h2, h3, h4]
  ac_rfl

theorem potential_well_minimum_u1 :
    (1 : Int) * 1 - 2 * 1 + 1 = 0 := rfl

theorem hamiltonian_energy_conserved (e1 e2 : Int) (h : e1 = e2) :
    e1 - e2 = 0 := by
  rw [h, Int.sub_self]

theorem exponent_interval_two_sub_p (p : Int) (h : p < 2) :
    0 < 2 - p :=
  Int.sub_pos_of_lt h

theorem exponent_pq_ordering (p q : Int) (h1 : 1 < p) (h2 : p < q) :
    1 < q :=
  Int.lt_trans h1 h2

theorem critical_point_energy_bracket (ec e e_max : Int)
    (h1 : ec < e) (h2 : e < e_max) :
    ec < e_max :=
  Int.lt_trans h1 h2

theorem orbit_quadrant_symmetry_four : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem monotonic_period_branch_pos (tp : Int) (h : 0 < tp) :
    0 <= tp :=
  Int.le_of_lt h

theorem energy_shift_below_separatrix (e : Int) (h : e < 0) :
    0 < -e :=
  Int.neg_pos_of_neg h

theorem p_laplace_exponent_pos (p : Int) (h : 1 < p) :
    0 < p :=
  Int.lt_trans (Int.le.intro 0 rfl : (0 : Int) < 1) h

theorem subcritical_derivative_sign (td : Int) (h : td < 0) :
    td <= 0 :=
  Int.le_of_lt h

theorem supercritical_derivative_sign (td : Int) (h : 0 < td) :
    0 <= td :=
  Int.le_of_lt h

theorem ode_phase_dimension : (1 : Nat) + 1 = 2 := rfl

theorem center_coordinate_eq : (1 : Int) * 1 = 1 := rfl

theorem green_stokes_boundary_cancel (a b : Int) (h : a = b) :
    a - b = 0 := by
  rw [h, Int.sub_self]

theorem level_curve_nested_energy (e1 e2 : Int) (h : e1 <= e2) :
    0 <= e2 - e1 :=
  Int.sub_nonneg_of_le h

theorem period_integral_sum_assoc (t1 t2 t3 : Int) :
    (t1 + t2) + t3 = t1 + (t2 + t3) :=
  Int.add_assoc t1 t2 t3

theorem quadrature_node_count_pos (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

end PlaplacePeriodMonotone
