/-
  arXiv:2612.10674 — Non-Perturbative QCD Inputs for Axion Phenomenology
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace QcdAxionCumulantKurtosis

def axionMassNum (chi : Int) : Int := chi
def digaKurtDefect (q4 q2 : Int) : Int := q4 - 3 * (q2 * q2)

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem top_charge_sq_nonneg (q : Int) : 0 <= q * q := sq_nonneg q

theorem top_charge_even_parity (q : Int) : (-q) * (-q) = q * q := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem top_charge_odd_cancel (q : Int) : (-q) + q = 0 := Int.add_left_neg q

theorem suscep_nonneg {q2 v : Int} (hq : 0 <= q2) (hv : 0 <= v) : 0 <= q2 * v :=
  Int.mul_nonneg hq hv

theorem diga_cumulant_exact (q2 : Int) :
    digaKurtDefect (3 * (q2 * q2) + q2) q2 = q2 := by
  unfold digaKurtDefect
  rw [Int.add_comm (3 * (q2 * q2)) q2, Int.add_sub_cancel]

theorem diga_cumulant_nonneg {q2 : Int} (hq : 0 <= q2) :
    0 <= digaKurtDefect (3 * (q2 * q2) + q2) q2 := by
  rw [diga_cumulant_exact]
  exact hq

theorem gaussian_zero_kurtosis (q2 : Int) :
    digaKurtDefect (3 * (q2 * q2)) q2 = 0 := by
  unfold digaKurtDefect
  exact Int.sub_self (3 * (q2 * q2))

theorem kurtosis_sign_flip {d : Int} (hd : 0 < d) : -d < 0 := by
  have ha := Int.add_lt_add_left hd (-d)
  rw [Int.add_left_neg, Int.add_zero] at ha
  exact ha

theorem axion_mass_pos {chi fSq : Int} (hc : 0 < chi) (hf : 0 < fSq) :
    0 < chi * fSq := Int.mul_pos hc hf

theorem misalignment_init_ratio (a0 fA th0 : Int) (h : a0 = fA * th0) :
    a0 - fA * th0 = 0 := by
  rw [h, Int.sub_self (fA * th0)]

theorem free_energy_theta_even (th : Int) : (-th) * (-th) = th * th := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem free_energy_quartic_even (th : Int) :
    ((-th) * (-th)) * ((-th) * (-th)) = (th * th) * (th * th) := by
  rw [free_energy_theta_even]

theorem temp_suscep_monotone_t {c1 c2 m : Int} (hc : c1 <= c2) (hm : 0 <= m) :
    c1 * m <= c2 * m := Int.mul_le_mul_of_nonneg_right hc hm

theorem chpt_pion_split (mu md : Int) (h1 : 0 <= mu) (h2 : 0 <= md) :
    0 <= mu + md := Int.add_nonneg h1 h2

theorem instanton_pos_neg_sum (nPlus nMinus : Int) :
    (nPlus - nMinus) + (nMinus - nPlus) = 0 := by
  have h1 : nPlus - nMinus = nPlus + -nMinus := Int.sub_eq_add_neg
  have h2 : nMinus - nPlus = nMinus + -nPlus := Int.sub_eq_add_neg
  rw [h1, h2, Int.add_assoc nPlus (-nMinus) (nMinus + -nPlus), ← Int.add_assoc (-nMinus) nMinus (-nPlus)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem lattice_vol_pos {l : Int} (hl : 0 < l) : 0 < l * l := Int.mul_pos hl hl

theorem continuum_extrap_gap {a1 a2 c : Int} (h : a1 <= a2) (hc : 0 <= c) :
    c * a1 <= c * a2 := Int.mul_le_mul_of_nonneg_left h hc

theorem axion_decay_const_pos {f : Int} (hf : 0 < f) : 0 < f * f := Int.mul_pos hf hf

theorem vacuum_energy_shift (f df : Int) (hdf : 0 <= df) : f <= f + df :=
  Int.le_add_of_nonneg_right hdf

theorem axion_qcd_chain {m1 m2 m3 : Int} (h1 : m1 <= m2) (h2 : m2 <= m3) :
    m1 <= m3 := Int.le_trans h1 h2

end QcdAxionCumulantKurtosis
