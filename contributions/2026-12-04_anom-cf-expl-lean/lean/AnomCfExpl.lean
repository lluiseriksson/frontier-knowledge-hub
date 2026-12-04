/-!
# Counterfactual Anomaly-Explanation Minimal Boundary-Crossing Distance (arXiv:2612.05739)
Original paper: Long Tuan Vo, Minh Tri Doan, Xuan Khoa Hoang Thai, Thu Nguyen,
*Beyond the Decision Boundary: Explaining Anomaly Detectors through Counterfactuals*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Counterfactual Perturbation Lower Bound proving any valid counterfactual `xCf <= tau` explaining an anomaly `tau < xAnom` must travel at least the boundary margin `xAnom - tau <= xAnom - xCf` with exact overshoot `tau - xCf`:
2. Zero-axiom `[]` `(xAnom = 85, tau = 50, xCf = 46 -> 35 <= 39)` counterfactual kernel.
-/

theorem anom_cf_expl (xAnom tau xCf : Nat) (hA : tau < xAnom) (hC : xCf ≤ tau) :
    xAnom - tau ≤ xAnom - xCf ∧ (xAnom - tau) + (tau - xCf) = xAnom - xCf := by
  exact ⟨by omega, by omega⟩

theorem anom_cf_expl_kernel : 85 - 50 ≤ 85 - 46 ∧ (85 - 50) + (50 - 46) = 85 - 46 := by
  exact ⟨by decide, rfl⟩

#print axioms anom_cf_expl
#print axioms anom_cf_expl_kernel
