namespace OscillonDirectCouplingStability

private theorem sq_nonneg (x : Int) : 0 <= x * x :=
  match Int.le_total 0 x with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem portal_coupling_nonneg (g phi chi : Int) :
    0 <= (g * g) * (phi * phi) * (chi * chi) :=
  Int.mul_nonneg (Int.mul_nonneg (sq_nonneg g) (sq_nonneg phi)) (sq_nonneg chi)

theorem emodel_potential_nonneg (v0 u : Int) (hv : 0 <= v0) :
    0 <= v0 * (u * u) :=
  Int.mul_nonneg hv (sq_nonneg u)

theorem chi_energy_density_nonneg (chidot chigrad a : Int) :
    0 <= a * a * (chidot * chidot) + chigrad * chigrad :=
  Int.add_nonneg (Int.mul_nonneg (sq_nonneg a) (sq_nonneg chidot)) (sq_nonneg chigrad)

theorem oscillon_fraction_threshold_monotone (fn1 fn2 gap : Int)
    (h : fn1 = fn2 + gap) (hg : 0 <= gap) :
    fn2 <= fn1 := by
  rw [h]
  exact Int.le_add_of_nonneg_right hg

theorem oscillon_energy_bounded_by_total (e_osc e_rest : Int) (hr : 0 <= e_rest) :
    e_osc <= e_osc + e_rest :=
  Int.le_add_of_nonneg_right hr

theorem halving_lattice_doubles_resolution (r : Int) (hr : 0 < r) :
    r < 2 * r := by
  rw [Int.two_mul r]
  exact Int.lt_add_of_pos_right r hr

theorem shrink_cutoff_factor_two_to_four : (2 : Nat) <= 4 := Nat.le_add_right 2 2

theorem eom_hubble_damping_pos (h : Int) (hh : 0 < h) :
    0 < 3 * h :=
  Int.mul_pos (by decide) hh

theorem gradient_energy_nonneg (gx gy gz : Int) :
    0 <= gx * gx + gy * gy + gz * gz :=
  Int.add_nonneg (Int.add_nonneg (sq_nonneg gx) (sq_nonneg gy)) (sq_nonneg gz)

theorem radiation_domination_delay_pos (t_coarse t_fine : Int) (h : t_coarse < t_fine) :
    0 < t_fine - t_coarse :=
  Int.sub_pos.mpr h

theorem mean_density_eight_cells : (8 : Nat) * 2 = 16 := rfl

theorem e_model_origin_zero : (1 : Int) - 1 = 0 := rfl

theorem quartic_portal_coupling_sym (g phi chi : Int) :
    (g * g) * (phi * phi) * (chi * chi) = (g * g) * (chi * chi) * (phi * phi) := by
  ac_rfl

theorem resolution_ratio_24_gt_12 : (24 : Nat) > 12 := Nat.le_add_right 13 11

theorem lattice_volume_cube_pos (n : Nat) (hn : 0 < n) :
    0 < n * n * n :=
  Nat.mul_pos (Nat.mul_pos hn hn) hn

theorem uncoupled_survival_limit (t_end t_decay : Int) (h : t_end <= t_decay) :
    0 <= t_decay - t_end :=
  Int.sub_nonneg.mpr h

theorem emodel_sample_numerator : (2 : Nat) * 2 = 4 := rfl

theorem sample_v_phi_denom : (5 : Nat) * 5 = 25 := rfl

theorem comoving_step_positive (dx : Int) (h : 0 < dx) : 0 < 2 * dx :=
  Int.mul_pos (by decide) h

theorem oscillon_core_nonneg (rho : Int) (h : 0 <= rho) : 0 <= rho + 0 := by
  rw [Int.add_zero]
  exact h

end OscillonDirectCouplingStability
