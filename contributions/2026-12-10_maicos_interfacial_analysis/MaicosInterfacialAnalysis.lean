namespace MaicosInterfacialAnalysis

theorem gibbs_dividing_surface_mass_balance (nw area rho : Int) :
    nw * (area * rho) = (area * rho) * nw :=
  Int.mul_comm nw (area * rho)

theorem dielectric_surface_outside_gibbs (rg2 excess : Int) (he : 0 < excess) :
    rg2 < rg2 + excess :=
  Int.lt_add_of_pos_right rg2 he

theorem dielectric_bulk_denom_pos (eps : Int) (he : 1 < eps) :
    0 < eps - 1 :=
  Int.sub_pos.mpr he

theorem annular_ring_area_pos (r d : Int) (hr : 0 < r) (hd : 0 < d) :
    0 < (r + d) * (r + d) - r * r := by
  have hex : (r + d) * (r + d) = r * r + (2 * (r * d) + d * d) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm d r, Int.two_mul (r * d)]
    ac_rfl
  rw [hex, Int.add_comm (r * r) (2 * (r * d) + d * d), Int.add_sub_cancel]
  exact Int.add_pos (Int.mul_pos (by decide) (Int.mul_pos hr hd)) (Int.mul_pos hd hd)

theorem young_laplace_surface_tension_scale (gamma r : Int) (hg : 0 < gamma) (hr : 0 < r) :
    0 < 2 * gamma ∧ 0 < r :=
  And.intro (Int.mul_pos (by decide) hg) hr

theorem laplace_smaller_droplet_higher_pressure (g r1 r2 : Int)
    (hg : 0 < g) (hr : r1 < r2) :
    2 * g * r1 < 2 * g * r2 :=
  Int.mul_lt_mul_of_pos_left hr (Int.mul_pos (by decide) hg)

theorem cnt_surface_tension_49_pos : (49 : Nat) > 0 := Nat.succ_pos 48

theorem cnt_axial_shift_20_decia : (20 : Nat) > 1 := Nat.le_add_right 2 18

theorem electrostatic_potential_drop_sign : (-35 : Int) < 0 := by decide

theorem inverse_radius_monotonicity (r0 rr : Int) (h0 : 0 < r0) (hr : r0 < rr) :
    0 < rr - r0 ∧ 0 < r0 * rr :=
  And.intro (Int.sub_pos.mpr hr) (Int.mul_pos h0 (Int.lt_trans h0 hr))

theorem spherical_shell_volume_diff_pos (ra rb : Int) (ha : 0 <= ra) (hab : ra < rb) :
    ra * ra < rb * rb := by
  have h1 : ra * ra <= ra * rb := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hab) ha
  have hb : 0 < rb := Int.lt_of_le_of_lt ha hab
  have h2 : ra * rb < rb * rb := Int.mul_lt_mul_of_pos_right hab hb
  exact Int.lt_of_le_of_lt h1 h2

theorem coordination_number_nonneg (rho g vol : Int)
    (hr : 0 <= rho) (hg : 0 <= g) (hv : 0 <= vol) :
    0 <= rho * g * vol :=
  Int.mul_nonneg (Int.mul_nonneg hr hg) hv

theorem linear_dielectric_response_scale (e0 chi : Int) (he : 0 <= e0) (hc : 0 <= chi) :
    0 <= e0 * chi :=
  Int.mul_nonneg he hc

theorem discretization_bins_positive (nbins : Nat) :
    0 < nbins + 1 :=
  Nat.succ_pos nbins

theorem covariance_variance_nonneg (v : Int) : 0 <= v * v :=
  match Int.le_total 0 v with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg v v]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem geometry_base_symmetry_cyl_sph : (3 : Nat) = 1 + 1 + 1 := rfl

theorem sample_cnt_radii_gap : (8 + 2 : Nat) * (8 + 2) - 8 * 8 = 36 := rfl

theorem sample_lw_gibbs_width : (108 : Nat) = 3 * 36 := rfl

theorem lipid_bilayer_inside_gds (z_dds z_gds : Int) (h : z_dds < z_gds) :
    0 < z_gds - z_dds :=
  Int.sub_pos.mpr h

theorem analytic_unit_test_conservation (e_num e_ana : Int) (h : e_num = e_ana) :
    e_num - e_ana = 0 := by
  rw [h, Int.sub_self]

end MaicosInterfacialAnalysis
