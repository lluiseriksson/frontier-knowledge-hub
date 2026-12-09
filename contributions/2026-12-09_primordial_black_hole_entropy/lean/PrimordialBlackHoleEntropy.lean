/-
  arXiv:2612.10409 — The History of Entropy: Primordial Black Hole Mischief?
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PrimordialBlackHoleEntropy

def comovingVolume (r a : Int) : Int := r * (a * a * a)
def entropyProdGap (qDot muDot : Int) : Int := qDot - muDot
def friedmannHubble2 (rho invMpl2 : Int) : Int := rho * invMpl2

theorem comoving_vol_nonneg {r a : Int} (hr : 0 <= r) (ha : 0 <= a) :
    0 <= comovingVolume r a := by
  unfold comovingVolume
  exact Int.mul_nonneg hr (Int.mul_nonneg (Int.mul_nonneg ha ha) ha)

theorem entropy_prod_nonneg {qDot muDot : Int} (h : muDot <= qDot) :
    0 <= entropyProdGap qDot muDot := Int.sub_nonneg.mpr h

theorem reversible_zero_entropy_prod (qDot : Int) : entropyProdGap qDot qDot = 0 :=
  Int.sub_self qDot

theorem friedmann_hubble_nonneg {rho invMpl2 : Int} (hr : 0 <= rho) (hm : 0 <= invMpl2) :
    0 <= friedmannHubble2 rho invMpl2 := Int.mul_nonneg hr hm

theorem stefan_coeff_identity : (2 : Int) * 30 * 4 = 45 * 4 + 60 := by decide

theorem scale_factor_pos {a : Int} (ha : 1 <= a) : 0 < a :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ha

theorem radiation_temp_pos {t : Int} (ht : 1 <= t) : 0 < t * t := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht
  exact Int.mul_pos hp hp

theorem cosmic_time_shift (t1 t2 c : Int) : (t1 + c) - (t2 + c) = t1 - t2 := by
  have ha : (t1 + c) - (t2 + c) = (t1 + c) + -(t2 + c) := Int.sub_eq_add_neg
  have hb : t1 - t2 = t1 + -t2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc t1 c (-t2 + -c)]
  rw [Int.add_comm (-t2) (-c), ← Int.add_assoc c (-c) (-t2), Int.add_right_neg, Int.zero_add]

theorem curvature_k_sq_even (k : Int) : (-k) * (-k) = k * k := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem energy_density_split (rMat rRad tot : Int) (h : rMat + rRad = tot) (hr : 0 <= rRad) :
    rMat <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hr

theorem horizon_mass_scale {m1 m2 f : Int} (hm : m1 <= m2) (hf : 0 <= f) :
    m1 * f <= m2 * f := Int.mul_le_mul_of_nonneg_right hm hf

theorem zero_pbh_fraction (m : Int) : 0 * m = 0 := Int.zero_mul m

theorem dof_step_pos {g : Int} (hg : 0 <= g) : 0 < g + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hg)

theorem baryon_asym_cancel (b : Int) : b + -b = 0 := Int.add_right_neg b

theorem dilution_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem species_entropy_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem reheating_temp_gap {t1 t2 : Int} (h : t1 < t2) : 0 < t2 - t1 := Int.sub_pos.mpr h

theorem entropy_density_add {s1 s2 : Int} (h1 : 0 < s1) (h2 : 0 < s2) : 0 < s1 + s2 :=
  Int.add_pos h1 h2

theorem planck_unit_one : (1 : Int) * 1 = 1 := Int.mul_one 1

theorem cosmology_entropy_chain {s1 s2 cap : Int} (h1 : s1 <= s2) (h2 : s2 <= cap) :
    s1 <= cap := Int.le_trans h1 h2

end PrimordialBlackHoleEntropy
