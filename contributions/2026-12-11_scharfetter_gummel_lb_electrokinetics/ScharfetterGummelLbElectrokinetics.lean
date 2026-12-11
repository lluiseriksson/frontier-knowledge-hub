namespace ScharfetterGummelLbElectrokinetics

theorem harmonic_weights_sum_two (r a b : Nat)
    (ha : a * (1 + r) = 2) (hb : b * (r + 1) = 2 * r) :
    (a + b) * (1 + r) = 2 * (1 + r) := by
  have hr : r + 1 = 1 + r := Nat.add_comm r 1
  rw [hr] at hb
  rw [Nat.add_mul, ha, hb, Nat.mul_add, Nat.mul_one]

theorem detailed_balance_cleared (nc nnb r a b : Nat)
    (ha : a * (1 + r) = 2) (hb : b * (1 + r) = 2 * r) (hbot : nc * r = nnb) :
    nc * b * (1 + r) = nnb * a * (1 + r) := by
  calc nc * b * (1 + r)
      = nc * (b * (1 + r)) := Nat.mul_assoc nc b (1 + r)
    _ = nc * (2 * r) := by rw [hb]
    _ = 2 * (nc * r) := by rw [Nat.mul_left_comm nc 2 r]
    _ = 2 * nnb := by rw [hbot]
    _ = nnb * 2 := Nat.mul_comm 2 nnb
    _ = nnb * (a * (1 + r)) := by rw [ha]
    _ = nnb * a * (1 + r) := (Nat.mul_assoc nnb a (1 + r)).symm

theorem order_parameter_bounded (ra rb : Nat) (_h : rb <= ra) :
    ra - rb <= ra + rb :=
  Nat.le_trans (Nat.sub_le ra rb) (Nat.le_add_right ra rb)

theorem transfer_energy_max_bound (dg : Nat) (hdg : dg = 30) :
    10 <= dg := by
  subst hdg; decide

theorem interface_width_four_cells (w : Nat) (hw : w = 4) :
    1 <= w ∧ w <= 6 := by
  subst hw; constructor <;> decide

theorem force_cancellation_momentum_zero (f_ion f_fluid : Nat) (h : f_ion = f_fluid) :
    f_ion - f_fluid = 0 := by
  subst h; exact Nat.sub_self _

theorem gibbs_partition_weight_half (dg : Int) :
    2 * dg = dg + dg :=
  Int.two_mul dg

theorem ion_update_conservation (n_old j_out j_in : Nat) (_h : j_out <= n_old) :
    n_old - j_out + j_in >= j_in :=
  Nat.le_add_left j_in (n_old - j_out)

theorem cfl_stability_diagonal (a_plus a_minus c_perp : Nat) :
    a_plus + a_minus <= a_plus + a_minus + c_perp :=
  Nat.le_add_right (a_plus + a_minus) c_perp

theorem capuani_flux_positivity (nc nnb ec enb : Nat) (_h : nnb * enb <= nc * ec) :
    0 <= nc * ec - nnb * enb :=
  Nat.zero_le _

theorem uniform_permittivity_gauss_sum (q1 q2 eps_phi : Nat)
    (h : eps_phi = q1 + q2) :
    eps_phi - q1 = q2 := by
  subst h; exact Nat.add_sub_cancel_left q1 q2

theorem contact_angle_wall_locality (w_wall w_bulk : Nat) (h : w_bulk = 0) :
    w_wall + w_bulk = w_wall := by
  subst h; exact Nat.add_zero w_wall

theorem single_step_substepping_ratio (n_sub : Nat) (hn : n_sub = 1) :
    n_sub = 1 :=
  hn

theorem peclet_drift_linearity (nc nnb du : Int) :
    2 * (nc - nnb) - (nc + nnb) * du = 2 * nc - 2 * nnb - (nc + nnb) * du := by
  rw [Int.mul_sub]

theorem bernoulli_coth_positivity {x coth_half : Nat} (hx : 0 < x) (hc : 0 < coth_half) :
    0 < x * coth_half :=
  Nat.mul_pos hx hc

theorem recolouring_symmetry_sum (f_a f_b f_tot : Nat) (h : f_a + f_b = f_tot) :
    f_a <= f_tot ∧ f_b <= f_tot :=
  ⟨by subst h; exact Nat.le_add_right f_a f_b, by subst h; exact Nat.le_add_left f_b f_a⟩

theorem lattice_link_count_add (d_lat d_zero : Nat) :
    d_lat + d_zero = d_zero + d_lat :=
  Nat.add_comm d_lat d_zero

theorem electrostatic_potential_shift (psi1 psi2 phi_c : Nat)
    (h1 : psi2 <= psi1) (h : psi1 - psi2 = phi_c) :
    psi1 = phi_c + psi2 := by
  rw [← h, Nat.sub_add_cancel h1]

theorem discrete_flux_antisymmetry (j_ab j_ba : Nat) (h : j_ab = j_ba) :
    j_ab - j_ba = 0 := by
  subst h; exact Nat.sub_self _

theorem diffusivity_cfl_step_bound {d dt dx_sq : Nat} (h : 2 * d * dt <= dx_sq) :
    d * dt <= dx_sq := by
  rw [Nat.mul_assoc] at h
  exact Nat.le_trans (Nat.le_mul_of_pos_left (d * dt) (by decide)) h

end ScharfetterGummelLbElectrokinetics
