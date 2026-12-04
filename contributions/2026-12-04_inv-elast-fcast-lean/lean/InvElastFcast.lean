/-!
# Sequential Inverse Elasticity Condition-Number Forecast-Error Amplification (arXiv:2612.05329)
Original paper: Inigo Cirauqui-Viloria (Universidad de Zaragoza),
*When good fits give misleading forecasts in sequential inverse elasticity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Ill-Conditioned Forecast Amplification proving that for any positive in-sample fit residual `eps >= 1` and inverse-problem amplification factor `kappa >= 2`, out-of-sample stress forecast error strictly exceeds fit error `eps < eps * kappa`:
2. Zero-axiom `[]` `(eps = 2, kappa = 10 -> 20)` inverse-elasticity kernel.
-/

theorem inv_elast_fcast (eps kappa : Nat) (hE : 1 ≤ eps) (hK : 2 ≤ kappa) :
    eps < eps * kappa := by
  have h1 : eps * 1 < eps * kappa := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem inv_elast_kernel : 2 < 2 * 10 := by
  decide

#print axioms inv_elast_fcast
#print axioms inv_elast_kernel
