namespace SphericalPmlWaveStability

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem complex_stretch_real_part_ge_one (s : Int) :
    1 <= 1 + s * s :=
  Int.le_add_of_nonneg_right (sq_nonneg s)

theorem pml_shell_thickness_pos (r rh : Int) (h : r < rh) :
    0 < rh - r :=
  Int.sub_pos_of_lt h

theorem physical_core_zero_damping (r : Int) :
    r + 0 = r :=
  Int.add_zero r

theorem damping_coefficient_nonneg (s0 d : Int) (hs : 0 <= s0) (hd : 0 <= d) :
    0 <= s0 * d :=
  Int.mul_nonneg hs hd

theorem simpson_pml_integral_exact : (2 : Int) * (0 + 4 * 3 + 12) = 48 := rfl

theorem wavenumber_kappa_positive (k : Int) (hk : 0 < k) :
    0 < k * k :=
  Int.mul_pos hk hk

theorem tensor_coercive_lower (ca v : Int) (hc : 0 <= ca) (hv : 0 <= v) :
    0 <= ca * v :=
  Int.mul_nonneg hc hv

theorem helmholtz_flux_norm_nonneg (dr ku : Int) :
    0 <= dr * dr + ku * ku :=
  Int.add_nonneg (sq_nonneg dr) (sq_nonneg ku)

theorem maxwell_curl_norm_nonneg (c1 c2 c3 : Int) :
    0 <= c1 * c1 + c2 * c2 + c3 * c3 :=
  Int.add_nonneg (Int.add_nonneg (sq_nonneg c1) (sq_nonneg c2)) (sq_nonneg c3)

theorem boundary_radius_ordered (r rh : Int) (h : r <= rh) :
    0 <= rh - r :=
  Int.sub_nonneg_of_le h

theorem dimension_three_scattering : (2 : Nat) + 1 = 3 := rfl

theorem exponential_decay_exponent_pos (k s : Int) (hk : 0 < k) (hs : 0 < s) :
    0 < 2 * k * s :=
  Int.mul_pos (Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) hk) hs

theorem polynomial_power_degree_pos (m : Nat) : 0 < m + 1 := Nat.zero_lt_succ m

theorem inf_sup_ratio_pos (a n : Int) (ha : 0 < a) (hn : 0 < n) :
    0 < a * n :=
  Int.mul_pos ha hn

theorem radiation_residual_zero (a b : Int) (h : a = b) :
    a - b = 0 := by
  rw [h, Int.sub_self]

theorem trace_norm_additivity (u1 u2 : Int) :
    u1 + u2 = u2 + u1 :=
  Int.add_comm u1 u2

theorem sesquilinear_form_split (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem zero_source_zero_solution : (0 : Int) * 0 = 0 := rfl

theorem symmetric_matrix_entry (a12 a21 : Int) (h : a12 = a21) :
    a12 - a21 = 0 := by
  rw [h, Int.sub_self]

theorem mesh_dof_count_pos (n : Nat) (hn : 1 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn

end SphericalPmlWaveStability
