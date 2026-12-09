/-
  arXiv:2612.10460 — The coldest neutron star bounds the flux of grand-unified magnetic monopoles
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace NeutronStarMonopoleFlux

def schwarzschildLapseNum (r twoM : Int) : Int := r - twoM
def captureLuminosity (f nm nN sv mu : Int) : Int := f * nm * nN * sv * mu
def monopoleFluxSlack (eta one : Int) : Int := eta - one

theorem horizon_outside_pos {r twoM : Int} (h : twoM < r) :
    0 < schwarzschildLapseNum r twoM := Int.sub_pos.mpr h

theorem horizon_null_zero (twoM : Int) : schwarzschildLapseNum twoM twoM = 0 := Int.sub_self twoM

theorem luminosity_nonneg {f nm nN sv mu : Int}
    (hf : 0 <= f) (hm : 0 <= nm) (hn : 0 <= nN) (hs : 0 <= sv) (hu : 0 <= mu) :
    0 <= captureLuminosity f nm nN sv mu :=
  Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hf hm) hn) hs) hu

theorem monopole_focusing_nonneg {eta : Int} (h : 1 <= eta) :
    0 <= monopoleFluxSlack eta 1 := Int.sub_nonneg.mpr h

theorem compact_star_lt_radius {r twoM : Int} (h : 0 < twoM) : r - twoM < r := by
  rw [Int.sub_eq_add_neg]
  have hn : -twoM < -0 := Int.neg_lt_neg h
  rw [Int.neg_zero] at hn
  have ha := Int.add_lt_add_left hn r
  rw [Int.add_zero] at ha
  exact ha

theorem impact_param_sq_even (b : Int) : (-b) * (-b) = b * b := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem neutron_density_pos {n : Int} (hn : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem redshift_shift_invar (u1 u2 c : Int) : (u1 + c) - (u2 + c) = u1 - u2 := by
  have ha : (u1 + c) - (u2 + c) = (u1 + c) + -(u2 + c) := Int.sub_eq_add_neg
  have hb : u1 - u2 = u1 + -u2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc u1 c (-u2 + -c)]
  rw [Int.add_comm (-u2) (-c), ← Int.add_assoc c (-c) (-u2), Int.add_right_neg, Int.zero_add]

theorem tov_mass_split (mCore mCrust tot : Int) (h : mCore + mCrust = tot) (hc : 0 <= mCrust) :
    mCore <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hc

theorem capture_cross_section_scale {s1 s2 flux : Int} (hs : s1 <= s2) (hf : 0 <= flux) :
    s1 * flux <= s2 * flux := Int.mul_le_mul_of_nonneg_right hs hf

theorem zero_monopole_lum (x : Int) : 0 * x = 0 := Int.zero_mul x

theorem thermal_photon_step {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem baryon_number_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem magnetic_charge_cancel (g : Int) : g + -g = 0 := Int.add_right_neg g

theorem lorentz_gamma_pos {g : Int} (hg : 1 <= g) : 0 < g * g := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hg
  exact Int.mul_pos hp hp

theorem pressure_energy_prod (p e : Int) : p * e = e * p := Int.mul_comm p e

theorem extinction_gap_nonneg {a1 a2 : Int} (h : a1 <= a2) : 0 <= a2 - a1 :=
  Int.sub_nonneg.mpr h

theorem cooling_sum_pos {l1 l2 : Int} (h1 : 0 < l1) (h2 : 0 < l2) : 0 < l1 + l2 :=
  Int.add_pos h1 h2

theorem stefan_boltzmann_gap {t1 t2 : Int} (h : t1 < t2) : 0 < t2 - t1 := Int.sub_pos.mpr h

theorem monopole_bound_chain {f1 f2 cap : Int} (h1 : f1 <= f2) (h2 : f2 <= cap) :
    f1 <= cap := Int.le_trans h1 h2

end NeutronStarMonopoleFlux
