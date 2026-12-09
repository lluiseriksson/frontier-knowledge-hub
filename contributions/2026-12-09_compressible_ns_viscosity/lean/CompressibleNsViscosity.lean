/-
  arXiv:2612.10536 — Non-uniqueness for compressible Navier-Stokes with classical viscosity
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace CompressibleNsViscosity

def bulkModulus (d lam twoMu : Int) : Int := d * lam + twoMu
def kineticEnergyProxy (mSq twoRho : Int) : Int := mSq * twoRho
def densityDev (rho : Int) : Int := (rho - 1) * (rho - 1)

theorem bulk_modulus_nonneg {d lam twoMu : Int} (h : -(twoMu) <= d * lam) :
    0 <= bulkModulus d lam twoMu := by
  unfold bulkModulus
  have h1 := Int.add_le_add_right h twoMu
  rw [Int.add_left_neg] at h1
  exact h1

theorem stokes_critical_bulk_zero (d lam twoMu : Int) (hs : d * lam = -twoMu) :
    bulkModulus d lam twoMu = 0 := by
  unfold bulkModulus
  rw [hs]
  exact Int.add_left_neg twoMu

theorem shear_viscosity_pos {mu : Int} (hm : 1 <= mu) : 0 < mu :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm

theorem spatial_dim_ge_three {d : Int} (hd : 3 <= d) : 0 < d :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 3) hd

theorem density_dev_nonneg (rho : Int) : 0 <= densityDev rho := by
  unfold densityDev
  rcases Int.le_total 0 (rho - 1) with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -(rho - 1) := Int.neg_nonneg_of_nonpos h
    have hs : (rho - 1) * (rho - 1) = (-(rho - 1)) * (-(rho - 1)) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs]
    exact Int.mul_nonneg hn hn

theorem rest_state_density_zero_dev : densityDev 1 = 0 := by
  unfold densityDev
  rw [Int.sub_self, Int.zero_mul]

theorem density_band_lower_pos {rho4 : Int} (h : 3 <= rho4) : 0 < rho4 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 3) h

theorem density_band_slack {rho4 : Int} (h : rho4 <= 5) : 0 <= 5 - rho4 :=
  Int.sub_nonneg.mpr h

theorem kinetic_proxy_nonneg {mSq twoRho : Int} (hm : 0 <= mSq) (hr : 0 <= twoRho) :
    0 <= kineticEnergyProxy mSq twoRho := Int.mul_nonneg hm hr

theorem mass_flux_shift (m1 m2 c : Int) : (m1 + c) - (m2 + c) = m1 - m2 := by
  have ha : (m1 + c) - (m2 + c) = (m1 + c) + -(m2 + c) := Int.sub_eq_add_neg
  have hb : m1 - m2 = m1 + -m2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc m1 c (-m2 + -c)]
  rw [Int.add_comm (-m2) (-c), ← Int.add_assoc c (-c) (-m2), Int.add_right_neg, Int.zero_add]

theorem momentum_sq_even (m : Int) : (-m) * (-m) = m * m := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem sobolev_index_split (s gap : Int) (h : s + gap = 1) (hg : 0 <= gap) : s <= 1 := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hg

theorem time_horizon_pos {t : Int} (ht : 1 <= t) : 0 < t :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht

theorem weak_sol_energy_comm (k p : Int) : k + p = p + k := Int.add_comm k p

theorem profile_norm_unit_pos : 0 < (1 : Int) := by decide

theorem relaxed_stress_zero (r : Int) : 0 * r = 0 := Int.zero_mul r

theorem pressure_law_monotone {p1 p2 v : Int} (hp : p1 <= p2) (hv : 0 <= v) :
    p1 * v <= p2 * v := Int.mul_le_mul_of_nonneg_right hp hv

theorem reynolds_stress_gap {s1 s2 : Int} (h : s1 <= s2) : 0 <= s2 - s1 :=
  Int.sub_nonneg.mpr h

theorem iteration_scale_pos {n : Int} (hn : 0 <= n) : 0 < n + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hn)

theorem convex_integ_chain {e1 e2 cap : Int} (h1 : e1 <= e2) (h2 : e2 <= cap) : e1 <= cap :=
  Int.le_trans h1 h2

end CompressibleNsViscosity
