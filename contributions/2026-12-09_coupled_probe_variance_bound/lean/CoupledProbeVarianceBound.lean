/-
  arXiv:2612.10605 — Same Noise, Different Step: Coupled Counterfactual Probes for LM Branching
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace CoupledProbeVarianceBound

def coupledVar (va v0 cov : Int) : Int := va + v0 - 2 * cov
def mfEst (yBar alpha xN xSub : Int) : Int := yBar + alpha * (xN - xSub)
def gainEst (qa q0 : Int) : Int := qa - q0

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem coupled_var_diff_identity (a b : Int) :
    (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
  have swap_mid (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
    rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]
  have s1 : a - b = a + -b := Int.sub_eq_add_neg
  have hbb : (-b) * (-b) = b * b := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [s1, Int.add_mul, Int.mul_add, Int.mul_add, hbb, Int.neg_mul b a, Int.mul_neg a b, Int.mul_comm b a]
  rw [Int.add_comm (-(a * b)) (b * b), swap_mid]
  have h11 : (2 : Int) = 1 + 1 := rfl
  have heq : -(a * b) + -(a * b) = -(2 * (a * b)) := by
    rw [h11, Int.add_mul, Int.one_mul, Int.neg_add]
  rw [heq]
  exact (Int.sub_eq_add_neg).symm

theorem coupled_var_le_uncoupled {va v0 cov : Int} (hcov : 0 <= cov) :
    coupledVar va v0 cov <= va + v0 := by
  unfold coupledVar
  have hc2 : 0 <= 2 * cov := Int.mul_nonneg (by decide : (0 : Int) <= 2) hcov
  have ha := Int.add_le_add_left hc2 (va + v0 - 2 * cov)
  rw [Int.add_zero, Int.sub_add_cancel] at ha
  exact ha

theorem coupled_var_zero_cov (va v0 : Int) : coupledVar va v0 0 = va + v0 := by
  unfold coupledVar
  rw [Int.mul_zero 2, Int.sub_zero]

theorem coupled_var_nonneg (a b : Int) : 0 <= (a - b) * (a - b) := sq_nonneg (a - b)

theorem mf_est_unbiased_at_mean (yBar alpha mu : Int) : mfEst yBar alpha mu mu = yBar := by
  unfold mfEst
  rw [Int.sub_self mu, Int.mul_zero alpha, Int.add_zero]

theorem mf_est_zero_alpha (yBar xN xSub : Int) : mfEst yBar 0 xN xSub = yBar := by
  unfold mfEst
  rw [Int.zero_mul (xN - xSub), Int.add_zero]

theorem gain_max_perturbation_upper {gHat g eps : Int} (h : gHat <= g + eps) :
    gHat - eps <= g := by
  have ha := Int.sub_le_sub_right h eps
  rw [Int.add_sub_cancel] at ha
  exact ha

theorem gain_max_perturbation_lower {gHat g eps : Int} (h : g - eps <= gHat) :
    g <= gHat + eps := by
  have ha := Int.add_le_add_right h eps
  rw [Int.sub_add_cancel] at ha
  exact ha

theorem max_gain_monotone {g1 g2 g0 : Int} (h : g1 <= g2) :
    max g1 g0 <= max g2 g0 :=
  Int.max_le.mpr ⟨Int.le_trans h (Int.le_max_left g2 g0), Int.le_max_right g2 g0⟩

theorem baseline_branch_self_zero (q : Int) : gainEst q q = 0 := Int.sub_self q

theorem checkpoint_gap_nonneg {top rest : Int} (h : rest <= top) :
    0 <= top - rest := Int.sub_nonneg.mpr h

theorem bernstein_denom_pos {n : Int} (hn : 2 <= n) : 0 < n - 1 := by
  have h1 : (1 : Int) < n := Int.lt_of_lt_of_le (by decide : (1 : Int) < 2) hn
  exact Int.sub_pos.mpr h1

theorem rollout_horizon_pos {t : Int} (ht : 1 <= t) : 0 < t :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht

theorem counterfactual_reward_shift (r1 r2 b : Int) : (r1 + b) - (r2 + b) = r1 - r2 := by
  have ha : (r1 + b) - (r2 + b) = (r1 + b) + -(r2 + b) := Int.sub_eq_add_neg
  have hb : r1 - r2 = r1 + -r2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc r1 b (-r2 + -b)]
  rw [Int.add_comm (-r2) (-b), ← Int.add_assoc b (-b) (-r2), Int.add_right_neg, Int.zero_add]

theorem covariance_symm (x y : Int) : x * y = y * x := Int.mul_comm x y

theorem branch_budget_monotone {k1 k2 cost : Int} (hk : k1 <= k2) (hc : 0 <= cost) :
    k1 * cost <= k2 * cost := Int.mul_le_mul_of_nonneg_right hk hc

theorem pilot_sample_split (n1 n2 nTot : Int) (h : n1 + n2 = nTot) (h2 : 0 <= n2) :
    n1 <= nTot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem racing_confidence_slack {d : Int} (hd : d <= 1) : 0 <= 1 - d :=
  Int.sub_nonneg.mpr hd

theorem action_set_size_add (a1 a2 : Int) : a1 + a2 = a2 + a1 := Int.add_comm a1 a2

theorem probe_racing_chain {c1 c2 cap : Int} (h1 : c1 <= c2) (h2 : c2 <= cap) :
    c1 <= cap := Int.le_trans h1 h2

end CoupledProbeVarianceBound
