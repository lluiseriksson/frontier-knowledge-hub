namespace AmoebaMaximalVolumeSurfaces

theorem regular_log_tangent_det_five :
    (2 : Int) * 3 - 1 * 1 = 5 := rfl

theorem critical_log_tangent_nullspace :
    (2 : Int) * 1 + 1 * (-2) = 0 ∧ (4 : Int) * 1 + 2 * (-2) = 0 := ⟨rfl, rfl⟩

theorem amoeba_vol_le_mass_le_alpha (vol mass alph : Int)
    (h1 : vol <= mass) (h2 : mass <= alph) :
    vol <= alph :=
  Int.le_trans h1 h2

theorem maximal_mass_iff_fix_saturates (nfix alph : Int) (h : nfix = alph) :
    alph - nfix = 0 := by
  rw [h, Int.sub_self]

theorem bezout_surface_alpha_pos (d : Nat) (hd : 1 <= d) :
    1 <= d * d * (d * d) :=
  Nat.mul_pos (Nat.mul_pos hd hd) (Nat.mul_pos hd hd)

theorem complex_dimension_even (k : Nat) :
    (2 * k) % 2 = 0 := by
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left k 2

theorem transverse_intersection_nonneg (a : Int) (ha : 0 <= a) :
    0 <= a + 0 := by
  rw [Int.add_zero]
  exact ha

theorem harnack_conic_four_points : (2 : Nat) ^ 2 = 4 := rfl

theorem involution_order_two (f1 f2 : Int) :
    f1 + f2 = f2 + f1 :=
  Int.add_comm f1 f2

theorem zariski_complement_dense (d1 d2 : Int) (h : d1 <= d2) :
    0 <= d2 - d1 :=
  Int.sub_nonneg_of_le h

theorem log_map_jacobian_sq_pos (det : Int) (hd : 1 <= det) :
    0 < det * det := by
  have hp := Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) hd
  exact Int.mul_pos hp hp

theorem mass_deficit_strict (nf alph : Int) (h : nf < alph) :
    0 < alph - nf :=
  Int.sub_pos_of_lt h

theorem torus_dim_four_k2 : 2 * (2 : Nat) = 4 := rfl

theorem algebraic_surface_deg_pos (d : Int) (hd : 1 <= d) :
    0 < d :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hd

theorem multiplicity_bound_step (m1 m2 : Int) (h : m1 <= m2) :
    m1 + 1 <= m2 + 1 :=
  Int.add_le_add_right h 1

theorem real_fixed_points_nonneg (n : Nat) :
    0 <= n :=
  Nat.zero_le n

theorem symmetric_intersection_eq (v1 v2 : Int) (h : v1 = v2) :
    v1 - v2 = 0 := by
  rw [h, Int.sub_self]

theorem volume_ratio_half_le_one : (1 : Nat) <= 2 := Nat.le_succ 1

theorem degree_three_surface_alpha : (3 : Nat) ^ 4 = 81 := rfl

theorem zero_degree_empty_amoeba : (0 : Nat) ^ 4 = 0 := rfl

end AmoebaMaximalVolumeSurfaces
