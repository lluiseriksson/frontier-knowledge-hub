/-
  arXiv:2612.10748 — Neyman-Pearson Randomized Threshold Tests & Likelihood Ratio Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PersuasionLikelihoodRatioTest

def npWeight (p0 _p1 phi : Int) : Int := p0 * phi
def npPower (_p0 p1 phi : Int) : Int := p1 * phi
def npAdvantage (p0 p1 phi : Int) : Int := (p1 - p0) * phi
def threshTest (x t rho s : Int) : Int :=
  if _ : t < x then s else if _ : x = t then rho else 0

theorem np_advantage_split (p0 p1 phi : Int) :
    npAdvantage p0 p1 phi = npPower p0 p1 phi - npWeight p0 p1 phi := by
  unfold npAdvantage npPower npWeight
  exact Int.sub_mul p1 p0 phi

theorem np_advantage_nonneg {p0 p1 phi : Int} (hlr : p0 <= p1) (hp : 0 <= phi) :
    0 <= npAdvantage p0 p1 phi := by
  unfold npAdvantage
  exact Int.mul_nonneg (Int.sub_nonneg.mpr hlr) hp

theorem np_power_ge_size {p0 p1 phi : Int} (hlr : p0 <= p1) (hp : 0 <= phi) :
    npWeight p0 p1 phi <= npPower p0 p1 phi := by
  have hd : 0 <= npPower p0 p1 phi - npWeight p0 p1 phi := by
    rw [← np_advantage_split]
    exact np_advantage_nonneg hlr hp
  exact Int.sub_nonneg.mp hd

theorem np_power_monotone {p0 p1 phi1 phi2 : Int} (hp1 : 0 <= p1) (h : phi1 <= phi2) :
    npPower p0 p1 phi1 <= npPower p0 p1 phi2 := by
  unfold npPower
  exact Int.mul_le_mul_of_nonneg_left h hp1

theorem np_weight_monotone {p0 p1 phi1 phi2 : Int} (hp0 : 0 <= p0) (h : phi1 <= phi2) :
    npWeight p0 p1 phi1 <= npWeight p0 p1 phi2 := by
  unfold npWeight
  exact Int.mul_le_mul_of_nonneg_left h hp0

theorem np_power_le_p1 {p0 p1 phi s : Int} (hp1 : 0 <= p1) (h : phi <= s) :
    npPower p0 p1 phi <= p1 * s := by
  unfold npPower
  exact Int.mul_le_mul_of_nonneg_left h hp1

theorem np_weight_le_p0 {p0 p1 phi s : Int} (hp0 : 0 <= p0) (h : phi <= s) :
    npWeight p0 p1 phi <= p0 * s := by
  unfold npWeight
  exact Int.mul_le_mul_of_nonneg_left h hp0

theorem np_power_nonneg {p0 p1 phi : Int} (hp1 : 0 <= p1) (hf : 0 <= phi) :
    0 <= npPower p0 p1 phi :=
  Int.mul_nonneg hp1 hf

theorem np_weight_nonneg {p0 p1 phi : Int} (hp0 : 0 <= p0) (hf : 0 <= phi) :
    0 <= npWeight p0 p1 phi :=
  Int.mul_nonneg hp0 hf

theorem np_zero_phi_power (p0 p1 : Int) : npPower p0 p1 0 = 0 := by
  unfold npPower
  exact Int.mul_zero p1

theorem np_zero_phi_weight (p0 p1 : Int) : npWeight p0 p1 0 = 0 := by
  unfold npWeight
  exact Int.mul_zero p0

theorem np_advantage_equal_dist (p phi : Int) : npAdvantage p p phi = 0 := by
  unfold npAdvantage
  rw [Int.sub_self, Int.zero_mul]

theorem thresh_test_above {x t rho s : Int} (h : t < x) :
    threshTest x t rho s = s := by
  unfold threshTest
  rw [dite_eq_left h]

theorem thresh_test_eq {t rho s : Int} :
    threshTest t t rho s = rho := by
  unfold threshTest
  have hnot : ¬ (t < t) := Int.lt_irrefl t
  rw [dite_eq_right hnot, dite_eq_left rfl]

theorem thresh_test_below {x t rho s : Int} (h : x < t) :
    threshTest x t rho s = 0 := by
  unfold threshTest
  have h1 : ¬ (t < x) := Int.not_lt.mpr (Int.le_of_lt h)
  have h2 : ¬ (x = t) := Int.ne_of_lt h
  rw [dite_eq_right h1, dite_eq_right h2]

theorem thresh_test_nonneg {x t rho s : Int} (hr : 0 <= rho) (hs : 0 <= s) :
    0 <= threshTest x t rho s := by
  unfold threshTest
  by_cases h1 : t < x
  · rw [dite_eq_left h1]; exact hs
  · rw [dite_eq_right h1]
    by_cases h2 : x = t
    · rw [dite_eq_left h2]; exact hr
    · rw [dite_eq_right h2]; exact Int.le_refl 0

theorem thresh_test_le_scale {x t rho s : Int} (hr : rho <= s) (hs : 0 <= s) :
    threshTest x t rho s <= s := by
  unfold threshTest
  by_cases h1 : t < x
  · rw [dite_eq_left h1]; exact Int.le_refl s
  · rw [dite_eq_right h1]
    by_cases h2 : x = t
    · rw [dite_eq_left h2]; exact hr
    · rw [dite_eq_right h2]; exact hs

theorem thresh_test_monotone_x {x1 x2 t rho s : Int} (h12 : x1 <= x2) (hr0 : 0 <= rho) (hrs : rho <= s) (hs : 0 <= s) :
    threshTest x1 t rho s <= threshTest x2 t rho s := by
  unfold threshTest
  by_cases a2 : t < x2
  · rw [dite_eq_left a2]
    by_cases a1 : t < x1
    · rw [dite_eq_left a1]; exact Int.le_refl s
    · rw [dite_eq_right a1]
      by_cases e1 : x1 = t
      · rw [dite_eq_left e1]; exact hrs
      · rw [dite_eq_right e1]; exact hs
  · rw [dite_eq_right a2]
    have hx2t : x2 <= t := Int.not_lt.mp a2
    have hx1t : x1 <= t := Int.le_trans h12 hx2t
    have na1 : ¬ (t < x1) := Int.not_lt.mpr hx1t
    rw [dite_eq_right na1]
    by_cases e2 : x2 = t
    · rw [dite_eq_left e2]
      by_cases e1 : x1 = t
      · rw [dite_eq_left e1]; exact Int.le_refl rho
      · rw [dite_eq_right e1]; exact hr0
    · rw [dite_eq_right e2]
      have hlt2 : x2 < t := by
        rcases Int.lt_trichotomy x2 t with hlt | heq | hgt
        · exact hlt
        · exact absurd heq e2
        · exact absurd hgt (Int.not_lt.mpr hx2t)
      have hlt1 : x1 < t := Int.lt_of_le_of_lt h12 hlt2
      have ne1 : ¬ (x1 = t) := Int.ne_of_lt hlt1
      rw [dite_eq_right ne1]; exact Int.le_refl 0

theorem two_step_budget_conservation (p0A p0B alpha : Int) :
    p0A + p0B = alpha -> p0B = alpha - p0A := by
  intro h
  rw [← h, Int.add_comm p0A p0B, Int.add_sub_cancel]

theorem np_swapping_bound {a b : Int} (h : a <= b) : a - b <= 0 :=
  Int.neg_nonneg.mp (by rw [Int.neg_sub]; exact Int.sub_nonneg.mpr h)

end PersuasionLikelihoodRatioTest
