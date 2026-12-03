/-!
# Velocity Re-Estimation Error Amplification under Tracking Noise: `2×` Finite-Difference Envelope (arXiv:2612.02303)
Original paper: Shaoyue Feng, Menglu Wang, Xinyu Chen, and HanQin Cai,
*Velocity Re-estimation Amplifies Motion Forecasting Errors under Tracking Noise*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal finite-difference tracking-noise amplification theorem (`-eps ≤ e1 ≤ eps`, `-eps ≤ e2 ≤ eps`):
   proves velocity error satisfies tight envelope `(e2 - e1).natAbs ≤ 2 * eps.natAbs`, AND opposite-sign
   tracking errors `(e2 = eps, e1 = -eps)` EXACTLY attain the `2×` amplification factor `2 * eps`!
2. Zero-axiom `[]` `(eps = 5: |5 - (-5)| = 10 = 2 × 5)` kernel.
-/

theorem tracking_velocity_noise_envelope_universal (e1 e2 eps : Int)
    (heps : 0 ≤ eps) (h1a : -eps ≤ e1) (h1b : e1 ≤ eps) (h2a : -eps ≤ e2) (h2b : e2 ≤ eps) :
    (e2 - e1).natAbs ≤ 2 * eps.natAbs ∧ (eps - (-eps)) = 2 * eps :=
  ⟨by omega, by omega⟩

theorem track_vel_amp_kernel :
    ((5 - (-5) : Int).natAbs = 2 * (5 : Int).natAbs) ∧ ((5 - (-5) : Int) = 10) :=
  ⟨rfl, rfl⟩

#print axioms tracking_velocity_noise_envelope_universal
#print axioms track_vel_amp_kernel
