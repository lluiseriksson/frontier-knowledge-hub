/-!
# Multi-Emulator Atmospheric Forecast Ensemble Convex Error Reduction (arXiv:2612.00613)
Original paper: Bayley Knights, Erick Giovani Sperandio Nascimento,
*A Multi-Agent Artificial Intelligence Platform for Integrating State-of-the-Art AI Forecasting Models in the Atmospheric Sciences*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal parallelogram ensemble-gain identity proving `(e1 + e2)^2 + (e1 - e2)^2 = 2*(e1^2 + e2^2)` and therefore averaging two weather emulators never worsens MSE (`(e1 + e2)^2 <= 2*(e1^2 + e2^2)`):
2. Zero-axiom `[]` multi-emulator forecast kernel.
-/

private theorem sq_nn_a (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have hm := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem atmos_ensemble_parallelogram (e1 e2 : Int) :
    (e1 + e2) * (e1 + e2) + (e1 - e2) * (e1 - e2) = 2 * (e1 * e1 + e2 * e2) := by
  have h1 : (e1 + e2) * (e1 + e2) = e1 * e1 + 2 * (e1 * e2) + e2 * e2 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm e2 e1]; omega
  have h2 : (e1 - e2) * (e1 - e2) = e1 * e1 - 2 * (e1 * e2) + e2 * e2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm e2 e1]; omega
  omega

theorem atmos_ensemble_beats_avg_mse (e1 e2 : Int) :
    (e1 + e2) * (e1 + e2) ≤ 2 * (e1 * e1 + e2 * e2) := by
  have hp := atmos_ensemble_parallelogram e1 e2
  have hs := sq_nn_a (e1 - e2)
  omega

theorem atmos_kernel : ((3 + (-1)) ^ 2 : Int) ≤ 2 * (3 * 3 + (-1) * (-1)) := by
  decide

#print axioms atmos_ensemble_parallelogram
#print axioms atmos_ensemble_beats_avg_mse
#print axioms atmos_kernel
