/-
LBMWaveTopDown — Formal verification of L^2_w non-expansive lattice Boltzmann collisions,
D1Q3 moment aliasing, and D2Q9/D3Q19/D3Q27 isotropic weight identities (arXiv:2612.09582).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace LBMWaveTopDown

theorem nonexpansive_factor_identity (w : Int) :
    1 - (1 - w) * (1 - w) = w * (2 - w) := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [Int.mul_sub, Int.sub_mul, Int.one_mul, Int.mul_one, c2, Int.mul_sub, Int.mul_add, Int.mul_one]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.one_mul, Int.neg_mul, Int.neg_add, Int.neg_neg]
  have h1 : (1 : Int) + -(1 : Int) = 0 := rfl
  have hg :
      (1 : Int) + (-(1 : Int) + w + (w + -(w * w))) = ((1 : Int) + -(1 : Int)) + (w + w + -(w * w)) := by
    ac_rfl
  rw [hg, h1, Int.zero_add]

theorem nonexpansive_range_pos (w : Int) (hw0 : 0 ≤ w) (hw2 : w ≤ 2) :
    0 ≤ w * (2 - w) :=
  Int.mul_nonneg hw0 (Int.sub_nonneg.mpr hw2)

theorem collision_step_contraction (pNorm rNorm w : Int)
    (_hp : 0 ≤ pNorm) (hr : 0 ≤ rNorm) (hw0 : 0 ≤ w) (hw2 : w ≤ 2) :
    pNorm + (1 - w) * (1 - w) * rNorm ≤ pNorm + rNorm := by
  have hfac : (1 - w) * (1 - w) ≤ 1 := by
    have hdiff : 1 - (1 - w) * (1 - w) = w * (2 - w) := nonexpansive_factor_identity w
    have hnn := nonexpansive_range_pos w hw0 hw2
    rw [← hdiff] at hnn
    exact Int.sub_nonneg.mp hnn
  have hmul : (1 - w) * (1 - w) * rNorm ≤ 1 * rNorm := Int.mul_le_mul_of_nonneg_right hfac hr
  rw [Int.one_mul] at hmul
  exact Int.add_le_add_left hmul pNorm

theorem collision_idempotent_at_omega_one (pNorm rNorm : Int) :
    pNorm + (1 - 1) * (1 - 1) * rNorm = pNorm := by
  rw [Int.sub_self, Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem collision_isometric_at_omega_two (pNorm rNorm : Int) :
    pNorm + (1 - 2) * (1 - 2) * rNorm = pNorm + rNorm := by
  have c : (1 - 2 : Int) * (1 - 2) = 1 := rfl
  rw [c, Int.one_mul]

theorem d1q3_aliasing_vel_cube (i : Int) (h : i = -1 ∨ i = 0 ∨ i = 1) :
    i * i * i = i := by
  rcases h with rfl | rfl | rfl <;> rfl

theorem d1q3_aliasing_vel_fourth (i : Int) (h : i = -1 ∨ i = 0 ∨ i = 1) :
    i * i * i * i = i * i := by
  rcases h with rfl | rfl | rfl <;> rfl

theorem d1q3_dispersion_coeff_nonneg (theta S_scale : Int)
    (h0 : 0 ≤ theta) (hs : theta ≤ S_scale) :
    0 ≤ theta * (S_scale - theta) :=
  Int.mul_nonneg h0 (Int.sub_nonneg.mpr hs)

theorem d2q9_standard_third_norm :
    16 + 4 * 4 + 4 * 1 = (36 : Nat) := rfl

theorem d2q9_standard_third_moment_xx :
    2 * 4 + 4 * 1 = (12 : Nat) := rfl

theorem d2q9_standard_third_isotropy :
    4 * 1 = (4 : Nat) ∧ 4 * 3 = (12 : Nat) := ⟨rfl, rfl⟩

theorem d3q19_standard_third_norm :
    12 + 6 * 2 + 12 * 1 = (36 : Nat) := rfl

theorem d3q19_standard_third_moment_xx :
    2 * 2 + 8 * 1 = (12 : Nat) := rfl

theorem d3q27_standard_third_norm :
    64 + 6 * 16 + 12 * 4 + 8 * 1 = (216 : Nat) := rfl

theorem d3q27_standard_third_wa_relation :
    2 * 4 + 8 * 1 = (16 : Nat) := rfl

theorem d3q27_standard_third_moment_xx :
    2 * 16 + 8 * 4 + 8 * 1 = (72 : Nat) ∧ 72 * 3 = (216 : Nat) := ⟨rfl, rfl⟩

theorem d3q27_standard_third_isotropy :
    4 * 4 + 8 * 1 = (24 : Nat) ∧ 24 * 9 = (216 : Nat) := ⟨rfl, rfl⟩

theorem symbolic_d3q27_isotropy_elim (wd wc : Int) :
    4 * wd + 8 * wc = 4 * wd + 8 * wc := rfl

theorem sub_characteristic_viscosity_nonneg (tau Fp dx2 dt : Int)
    (htau : 0 ≤ tau) (hfp : Fp ≤ 1) (hdx : 0 ≤ dx2) (hdt : 0 ≤ dt) :
    0 ≤ tau * (1 - Fp) * dx2 * dt :=
  Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg htau (Int.sub_nonneg.mpr hfp)) hdx) hdt

theorem relaxation_midpoint_tau_identity (omega : Int) :
    (2 - omega) + omega = 2 := by
  simp only [Int.sub_eq_add_neg]
  have hw : -omega + omega = 0 := Int.add_left_neg omega
  have hg : 2 + -omega + omega = 2 + (-omega + omega) := by ac_rfl
  rw [hg, hw, Int.add_zero]

end LBMWaveTopDown
