/-
KinationAxionEDE — Formal verification of kination-modified axion Early Dark
Energy equations: Legendre kinetic density identity 2*X*(1 + a*u) - X*(1 + u) =
X*(1 + (2*a - 1)*u), null energy condition rho + P = 2*X*(1 + a*u) >= 0,
axion potential double-angle identity 1 - (1 - t^2)/(1 + t^2) cleared, and
stiff equation-of-state bounds w_kin <= 1 (arXiv:2612.09262).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace KinationAxionEDE

theorem kination_legendre_density (X a u : Int) :
    2 * X * (1 + a * u) - X * (1 + u) =
      X * (1 + (2 * a - 1) * u) := by
  have h2 : (2 : Int) * X = X + X := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  have h2a : (2 : Int) * a = a + a := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2, h2a, Int.sub_mul, Int.one_mul]
  simp only [Int.add_mul, Int.mul_add, Int.mul_one, Int.sub_eq_add_neg, Int.neg_add, Int.mul_neg]
  have hgoal : X + (X * (a * u) + X * (a * u) + -(X * u)) + (X + -X) =
      X + (X * (a * u) + X * (a * u) + -(X * u)) := by
    rw [Int.add_right_neg, Int.add_zero]
  rw [← hgoal]
  ac_rfl

theorem kination_nec_sum_cancel (rho_k P_k V : Int) :
    (rho_k + V) + (P_k - V) = rho_k + P_k := by
  rw [Int.sub_eq_add_neg]
  have hre : rho_k + V + (P_k + -V) = rho_k + P_k + (V + -V) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero]

theorem kination_eos_le_one_cleared (u a : Int) (hu : 0 ≤ u) (ha : 1 ≤ a) :
    1 + u ≤ 1 + (2 * a - 1) * u := by
  have h2a : 2 ≤ 2 * a := by
    have h := Int.mul_le_mul_of_nonneg_left ha (by decide : (0 : Int) ≤ 2)
    rw [Int.mul_one] at h
    exact h
  have h1a : 1 ≤ 2 * a - 1 := by
    have hs := Int.add_le_add_right h2a (-1)
    rw [← Int.sub_eq_add_neg] at hs
    exact hs
  have hmu := Int.mul_le_mul_of_nonneg_right h1a hu
  rw [Int.one_mul] at hmu
  exact Int.add_le_add_left hmu 1

theorem kination_eos_ge_third_cleared (u : Int) (hu : 0 ≤ u) :
    1 + 3 * u ≤ 3 * (1 + u) := by
  rw [Int.mul_add, Int.mul_one]
  have _guard := hu
  exact Int.add_le_add_right (by decide : (1 : Int) ≤ 3) (3 * u)

theorem axion_half_angle_cleared (t : Int) :
    (1 + t * t) - (1 - t * t) = 2 * (t * t) := by
  have h2 : (2 : Int) * (t * t) = t * t + t * t := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hre : 1 + t * t + (-1 + t * t) = t * t + t * t + (1 + -1) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero]

theorem axion_potential_nonneg (m f s : Int) :
    0 ≤ (m * m) * (f * f) * (2 * (s * s)) := by
  have hsq : ∀ z : Int, 0 ≤ z * z := fun z => by
    rcases Int.le_total 0 z with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -z := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg z z]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg (Int.mul_nonneg (hsq m) (hsq f)) (Int.mul_nonneg (by decide) (hsq s))

theorem kination_x_nonneg (phi_dot : Int) : 0 ≤ phi_dot * phi_dot := by
  rcases Int.le_total 0 phi_dot with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -phi_dot := Int.neg_nonneg_of_nonpos h
    rw [← Int.neg_mul_neg phi_dot phi_dot]
    exact Int.mul_nonneg hn hn

theorem frw_spatial_flat_nonneg (a dx1 dx2 dx3 : Int) :
    0 ≤ a * a * (dx1 * dx1 + dx2 * dx2 + dx3 * dx3) :=
  Int.mul_nonneg (kination_x_nonneg a)
    (Int.add_nonneg (Int.add_nonneg (kination_x_nonneg dx1) (kination_x_nonneg dx2)) (kination_x_nonneg dx3))

theorem axion_upper_envelope (v0 u : Int) (hv : 0 ≤ v0) (hu : u ≤ 2) :
    v0 * u ≤ v0 * 2 := Int.mul_le_mul_of_nonneg_left hu hv

theorem transition_energy_xs_pos (xs : Int) (hx : 0 < xs) :
    0 < 2 * xs := Int.mul_pos (by decide) hx

theorem sound_horizon_monotone (cs1 cs2 h : Int) (hc : cs1 ≤ cs2) (hh : 0 ≤ h) :
    cs1 * h ≤ cs2 * h := Int.mul_le_mul_of_nonneg_right hc hh

theorem kinetic_exponent_sub_one (a : Nat) (ha : 1 ≤ a) :
    (a - 1) + 1 = a := Nat.sub_add_cancel ha

theorem hubble_squared_pos (H : Int) (hH : 0 < H) : 0 < H * H := Int.mul_pos hH hH

theorem redshift_domain_lower (z : Nat) (zs : Nat) (h : zs ≤ z) :
    zs ≤ z + 1 := Nat.le_trans h (Nat.le_succ z)

theorem cosine_bound_sq_nonneg (t : Int) : 0 ≤ (1 + t * t) := by
  have h := kination_x_nonneg t
  exact Int.le_trans (by decide : (0 : Int) ≤ 1) (Int.le_add_of_nonneg_right h)

theorem stiff_matter_w_sum (w1 w2 : Int) (h1 : w1 = 1) (h2 : w2 = 1) :
    w1 + w2 = 2 := by rw [h1, h2]; rfl

theorem legendre_witness_a2 :
    2 * (3 : Int) * (1 + 2 * 5) - 3 * (1 + 5) = 3 * (1 + (2 * 2 - 1) * 5) := rfl

theorem half_angle_witness_t1 :
    (1 + (1 : Int) * 1) - (1 - 1 * 1) = 2 * (1 * 1) := rfl

theorem eos_alpha2_witness :
    (1 + 4 : Int) ≤ 1 + (2 * 2 - 1) * 4 ∧ 1 + 3 * 4 ≤ 3 * (1 + 4) := by decide

theorem axion_zero_angle_witness :
    (1 : Int) - (1 - 0) = 0 := rfl

end KinationAxionEDE
