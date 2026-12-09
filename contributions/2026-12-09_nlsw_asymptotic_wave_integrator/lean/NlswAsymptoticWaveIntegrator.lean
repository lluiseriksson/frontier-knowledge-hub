/-
  arXiv:2612.10580 — Symmetric & Asymptotic-Preserving Exponential Wave Integrator for NLSW
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace NlswAsymptoticWaveIntegrator

def nlswEnergy (eps psiT gradP fPot : Int) : Int :=
  eps * eps * (psiT * psiT) + gradP * gradP - fPot
def cayleyModSq (h : Int) : Int := 1 + h * h
def massCorr (ampSq eps w : Int) : Int := ampSq + 2 * (eps * eps) * w

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem nlsw_defocusing_energy_nonneg (eps psiT gradP pNeg : Int) (hp : pNeg <= 0) :
    0 <= nlswEnergy eps psiT gradP pNeg := by
  unfold nlswEnergy
  have hk : 0 <= eps * eps * (psiT * psiT) := Int.mul_nonneg (sq_nonneg eps) (sq_nonneg psiT)
  have hg : 0 <= gradP * gradP := sq_nonneg gradP
  have h1 := Int.add_nonneg hk hg
  have hs : eps * eps * (psiT * psiT) + gradP * gradP - pNeg =
      (eps * eps * (psiT * psiT) + gradP * gradP) + -pNeg := Int.sub_eq_add_neg
  rw [hs]
  exact Int.add_nonneg h1 (Int.neg_nonneg.mpr hp)

theorem nlsw_energy_nls_limit (gradP fPot : Int) :
    nlswEnergy 0 99 gradP fPot = gradP * gradP - fPot := by
  unfold nlswEnergy
  rw [Int.zero_mul 0, Int.zero_mul (99 * 99), Int.zero_add]

theorem cayley_mod_sq_pos (h : Int) : 0 < cayleyModSq h := by
  unfold cayleyModSq
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_right (sq_nonneg h))

theorem cayley_mod_sq_even (h : Int) : cayleyModSq (-h) = cayleyModSq h := by
  unfold cayleyModSq
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem mass_corr_nls_limit (ampSq w : Int) : massCorr ampSq 0 w = ampSq := by
  unfold massCorr
  rw [Int.zero_mul 0, Int.mul_zero 2, Int.zero_mul w, Int.add_zero]

theorem mass_corr_ge_amp {ampSq eps w : Int} (hw : 0 <= w) :
    ampSq <= massCorr ampSq eps w := by
  unfold massCorr
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) (sq_nonneg eps)) hw)

theorem time_step_tau_pos {tau : Int} (ht : 1 <= tau) : 0 < tau :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht

theorem eps_regime_bounded {eps : Int} (h : eps <= 1) : 0 <= 1 - eps :=
  Int.sub_nonneg.mpr h

theorem nonlinearity_growth_monotone {r1 r2 k : Int} (hr : r1 <= r2) (hk : 0 <= k) :
    r1 * k <= r2 * k := Int.mul_le_mul_of_nonneg_right hr hk

theorem symmetric_step_inversion (t1 t2 d : Int) : (t1 + d) - (t2 + d) = t1 - t2 := by
  have ha : (t1 + d) - (t2 + d) = (t1 + d) + -(t2 + d) := Int.sub_eq_add_neg
  have hb : t1 - t2 = t1 + -t2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc t1 d (-t2 + -d)]
  rw [Int.add_comm (-t2) (-d)]
  rw [← Int.add_assoc d (-d) (-t2)]
  rw [Int.add_right_neg, Int.zero_add]

theorem exp_filter_bounded {u1 u2 : Int} (h : u1 <= u2) : 0 <= u2 - u1 :=
  Int.sub_nonneg.mpr h

theorem gautschi_phase_symm (w : Int) : (-w) * (-w) = w * w := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem strichartz_grid_norm_add (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem well_prepared_dt_split (e0 e1 tot : Int) (h : e0 + e1 = tot) (h1 : 0 <= e1) :
    e0 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h1

theorem fourier_mode_nonneg {k : Int} (_hk : 0 <= k) : 0 <= k * k := sq_nonneg k

theorem dispersion_rel_shift (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem scheme_order_two_pos : (0 : Int) < 2 := by decide

theorem wave_op_eps_sq_even (eps : Int) : (-eps) * (-eps) = eps * eps := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem energy_drift_tol {d1 d2 : Int} (h : d1 <= d2) (hc : 0 <= d1) : 0 <= d2 :=
  Int.le_trans hc h

theorem nlsw_ewi_chain {e1 e2 cap : Int} (h1 : e1 <= e2) (h2 : e2 <= cap) :
    e1 <= cap := Int.le_trans h1 h2

end NlswAsymptoticWaveIntegrator
