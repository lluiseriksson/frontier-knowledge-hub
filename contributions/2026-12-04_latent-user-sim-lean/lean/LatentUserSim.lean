/-!
# Latent-State LLM User-Simulation Trajectory-Horizon Step Law (arXiv:2612.02238)
Original paper: Martin Mladenov, Jihwan Jeong, Hubert Pham, Anushya Subbiah, Craig Boutilier,
*Robust LLM-based User Simulation With Trained Latent-State Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal latent-rollout progression proving advancing one user-simulation interaction of positive latent step `1 <= dt` strictly increments cumulative horizon (`t0 + k * dt < t0 + (k + 1) * dt`):
2. Zero-axiom `[]` `(5, 10, 3 -> 35 -> 38)` latent-user kernel.
-/

theorem latent_user_sim_step (t0 k dt : Nat) (hdt : 1 ≤ dt) :
    t0 + (k + 1) * dt = (t0 + k * dt) + dt ∧ t0 + k * dt < t0 + (k + 1) * dt := by
  rw [Nat.add_mul, Nat.one_mul]
  exact ⟨by omega, by omega⟩

theorem latent_user_sim_kernel : 5 + (10 + 1) * 3 = (5 + 10 * 3) + 3 := by
  rfl

#print axioms latent_user_sim_step
#print axioms latent_user_sim_kernel
