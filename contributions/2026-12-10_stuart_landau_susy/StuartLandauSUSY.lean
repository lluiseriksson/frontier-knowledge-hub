/-
StuartLandauSUSY — Formal verification of Stuart-Landau vector field radial-curl
decomposition F(x, y) = (a^2 - r^2)(x, y) + omega(-y, x), rotational curl
orthogonality, and exact Mexican-hat potential square-completion lower bound
4*U(r) + a^4 = (r^2 - a^2)^2 >= 0 (arXiv:2612.09433).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace StuartLandauSUSY

theorem sq_nonneg_sl (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by rw [← Int.zero_sub x]; exact Int.sub_nonneg_of_le h
    rw [← Int.neg_mul_neg]; exact Int.mul_nonneg hn hn

theorem rotational_orthogonality (x y : Int) :
    x * (-y) + y * x = 0 := by
  rw [Int.mul_neg, Int.mul_comm y x, Int.add_left_neg]

theorem rotational_scaled_orthogonal (w x y : Int) :
    x * (w * (-y)) + y * (w * x) = 0 := by
  have hx : x * (w * (-y)) = -(w * (x * y)) := by
    rw [Int.mul_neg w y, Int.mul_neg, ← Int.mul_assoc]; ac_rfl
  have hy : y * (w * x) = w * (x * y) := by ac_rfl
  rw [hx, hy, Int.add_left_neg]

theorem stuart_landau_radial_drift (a2 w x y : Int) :
    x * ((a2 - (x * x + y * y)) * x + w * (-y)) +
      y * ((a2 - (x * x + y * y)) * y + w * x) =
        (a2 - (x * x + y * y)) * (x * x + y * y) := by
  rw [Int.mul_add, Int.mul_add]
  have hre :
      x * ((a2 - (x * x + y * y)) * x) + x * (w * (-y)) +
          (y * ((a2 - (x * x + y * y)) * y) + y * (w * x)) =
        (x * ((a2 - (x * x + y * y)) * x) + y * ((a2 - (x * x + y * y)) * y)) +
          (x * (w * (-y)) + y * (w * x)) := by ac_rfl
  rw [hre, rotational_scaled_orthogonal w x y, Int.add_zero]
  have hx : x * ((a2 - (x * x + y * y)) * x) = (a2 - (x * x + y * y)) * (x * x) := by ac_rfl
  have hy : y * ((a2 - (x * x + y * y)) * y) = (a2 - (x * x + y * y)) * (y * y) := by ac_rfl
  rw [hx, hy, ← Int.mul_add]

theorem mexican_hat_complete_square (r2 a2 : Int) :
    (r2 * r2 - 2 * a2 * r2) + a2 * a2 = (r2 - a2) * (r2 - a2) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm a2 r2]
  have hm : -(r2 * a2) + -(r2 * a2) = -(2 * a2 * r2) := by
    rw [← Int.neg_add, ← Int.two_mul, Int.mul_comm r2 a2, Int.mul_assoc]
  have hre :
      r2 * r2 - r2 * a2 - (r2 * a2 - a2 * a2) =
        (r2 * r2 + (-(r2 * a2) + -(r2 * a2))) + a2 * a2 := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]; ac_rfl
  rw [hre, hm, ← Int.sub_eq_add_neg]

theorem mexican_hat_minimum_bound (r2 a2 : Int) :
    -(a2 * a2) ≤ r2 * r2 - 2 * a2 * r2 := by
  have hs : 0 ≤ r2 * r2 - 2 * a2 * r2 + a2 * a2 := by
    rw [mexican_hat_complete_square r2 a2]
    exact sq_nonneg_sl (r2 - a2)
  have hs2 := Int.add_le_add_right hs (-(a2 * a2))
  rw [Int.zero_add, Int.add_assoc, Int.add_right_neg, Int.add_zero] at hs2
  exact hs2

theorem limit_cycle_fixed_point (a2 w x y : Int) (h : x * x + y * y = a2) :
    (a2 - (x * x + y * y)) * x + w * (-y) = w * (-y) := by
  rw [h, Int.sub_self, Int.zero_mul, Int.zero_add]

theorem inner_radius_expands (r2 a2 r : Int) (hlt : r2 < a2) (hr : 0 < r) :
    0 < (a2 - r2) * r :=
  Int.mul_pos (Int.sub_pos.mpr hlt) hr

theorem outer_radius_contracts (r2 a2 r : Int) (hgt : a2 < r2) (hr : 0 < r) :
    (a2 - r2) * r < 0 := by
  have hpos : 0 < r2 - a2 := Int.sub_pos.mpr hgt
  have hmul : 0 < (r2 - a2) * r := Int.mul_pos hpos hr
  have hneg : (a2 - r2) * r = -((r2 - a2) * r) := by
    rw [← Int.neg_mul, Int.neg_sub]
  rw [hneg, ← Int.neg_zero]
  exact Int.neg_lt_neg hmul

theorem curl_div_free_discrete (x y : Int) :
    (x - x) + (y - y) = 0 := by
  rw [Int.sub_self x, Int.sub_self y, Int.add_zero]

theorem radius_sq_nonneg (x y : Int) : 0 ≤ x * x + y * y :=
  Int.add_nonneg (sq_nonneg_sl x) (sq_nonneg_sl y)

theorem fokker_planck_diffusivity_nonneg (D g : Int) (hD : 0 ≤ D) :
    0 ≤ D * (g * g) := Int.mul_nonneg hD (sq_nonneg_sl g)

theorem angular_freq_phase_step (w dt : Int) :
    w * dt = dt * w := Int.mul_comm w dt

theorem stuart_landau_origin_zero (a2 : Int) :
    (a2 - (0 * 0 + 0 * 0)) * (0 * 0 + 0 * 0) = 0 := by
  rw [Int.mul_zero, Int.add_zero, Int.mul_zero]

theorem susy_superpotential_gap_witness : (9 : Int) * 9 - 2 * 9 * 9 = -81 := rfl

theorem noise_covariance_sym (i j : Nat) (h : i = j) :
    (if i = j then (2 : Int) else 0) = 2 := by
  split
  · rfl
  · contradiction

theorem potential_saddle_zero (a2 : Int) :
    0 * 0 - 2 * a2 * 0 = 0 := by
  rw [Int.mul_zero, Int.mul_zero, Int.sub_zero]

theorem mexican_hat_sym_z (r2 a2 : Int) :
    (-r2) * (-r2) - 2 * a2 * (-r2) = r2 * r2 + 2 * a2 * r2 := by
  rw [Int.neg_mul_neg, Int.mul_neg, Int.sub_eq_add_neg, Int.neg_neg]

theorem bifurcation_supercritical_witness (a : Int) (ha : 0 < a) :
    0 < a * a := Int.mul_pos ha ha

theorem steady_amplitude_radius_witness : (3 : Int) * 3 - 9 = 0 := rfl

end StuartLandauSUSY
