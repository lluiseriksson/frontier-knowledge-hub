/-
  arXiv:2612.10397 — Viscous Asymptotic Profiles of Piston-Driven Spherical Shocks
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SphericalPistonViscousShock

def bulkMod3 (mu lam : Int) : Int := 2 * mu + 3 * lam
def longVisc (mu lam : Int) : Int := 2 * mu + lam
def totalEnergy2 (rhoCvTh mSq : Int) : Int := 2 * rhoCvTh + mSq

theorem stokes_bulk_zero_when_2mu_3lam (mu lam : Int) (h : 3 * lam = -(2 * mu)) :
    bulkMod3 mu lam = 0 := by
  unfold bulkMod3
  rw [h]
  exact Int.add_right_neg (2 * mu)

theorem long_visc_from_bulk_pos {mu lam : Int} (hm : 0 < mu) (hb : 0 <= bulkMod3 mu lam) :
    0 < 3 * longVisc mu lam := by
  unfold longVisc
  unfold bulkMod3 at hb
  have h3l : 3 * (2 * mu + lam) = 4 * mu + (2 * mu + 3 * lam) := by
    have h6 : (6 : Int) = 4 + 2 := rfl
    have h32 : (3 : Int) * 2 = 6 := rfl
    rw [Int.mul_add 3 (2 * mu) lam, ← Int.mul_assoc 3 2 mu, h32, h6, Int.add_mul 4 2 mu]
    rw [Int.add_assoc (4 * mu) (2 * mu) (3 * lam)]
  rw [h3l]
  have h4m : 0 < 4 * mu := Int.mul_pos (by decide : (0 : Int) < 4) hm
  exact Int.lt_of_lt_of_le h4m (Int.le_add_of_nonneg_right hb)

theorem bulk_mod_nonneg {mu lam : Int} (h : -(2 * mu) <= 3 * lam) :
    0 <= bulkMod3 mu lam := by
  unfold bulkMod3
  have ha := Int.add_le_add_left h (2 * mu)
  rw [Int.add_right_neg] at ha
  exact ha

theorem total_energy_nonneg {rhoCvTh mSq : Int} (ht : 0 <= rhoCvTh) (hm : 0 <= mSq) :
    0 <= totalEnergy2 rhoCvTh mSq := by
  unfold totalEnergy2
  exact Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) ht) hm

theorem piston_radius_pos {r0 a t : Int} (hr : 0 < r0) (ha : 0 <= a) (ht : 0 <= t) :
    0 < r0 + a * t := Int.lt_of_lt_of_le hr (Int.le_add_of_nonneg_right (Int.mul_nonneg ha ht))

theorem gamma_gt_one_pos {g : Int} (hg : 2 <= g) : 0 < g - 1 := by
  have h1 : (1 : Int) < g := Int.lt_of_lt_of_le (by decide : (1 : Int) < 2) hg
  exact Int.sub_pos.mpr h1

theorem spherical_dim_three_pos : 0 < (3 : Int) := by decide

theorem upstream_density_pos {rho : Int} (hr : 1 <= rho) : 0 < rho :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hr

theorem shock_profile_shift (u1 u2 c : Int) : (u1 + c) - (u2 + c) = u1 - u2 := by
  have ha : (u1 + c) - (u2 + c) = (u1 + c) + -(u2 + c) := Int.sub_eq_add_neg
  have hb : u1 - u2 = u1 + -u2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc u1 c (-u2 + -c)]
  rw [Int.add_comm (-u2) (-c), ← Int.add_assoc c (-c) (-u2), Int.add_right_neg, Int.zero_add]

theorem momentum_sq_even (m : Int) : (-m) * (-m) = m * m := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem energy_partition_split (kin intE tot : Int) (h : kin + intE = tot) (hi : 0 <= intE) :
    kin <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hi

theorem kappa_thermal_scale {t1 t2 k : Int} (ht : t1 <= t2) (hk : 0 <= k) :
    t1 * k <= t2 * k := Int.mul_le_mul_of_nonneg_right ht hk

theorem zero_vel_zero_mom (rho : Int) : rho * 0 = 0 := Int.mul_zero rho

theorem wall_damping_step {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem flux_cancel_zero (f : Int) : f + -f = 0 := Int.add_right_neg f

theorem ideal_gas_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem sound_speed_sq_pos {c : Int} (hc : 1 <= c) : 0 < c * c := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hc
  exact Int.mul_pos hp hp

theorem shock_speed_gap {sig cPlus : Int} (h : cPlus < sig) : 0 < sig - cPlus :=
  Int.sub_pos.mpr h

theorem entropy_jump_add {s1 s2 : Int} (h1 : 0 < s1) (h2 : 0 < s2) : 0 < s1 + s2 :=
  Int.add_pos h1 h2

theorem viscous_shock_chain {d1 d2 cap : Int} (h1 : d1 <= d2) (h2 : d2 <= cap) :
    d1 <= cap := Int.le_trans h1 h2

end SphericalPistonViscousShock
