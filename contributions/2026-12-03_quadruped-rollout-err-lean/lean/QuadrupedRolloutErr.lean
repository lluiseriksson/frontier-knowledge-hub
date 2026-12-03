/-!
# Compressed Learned Quadruped Simulator: Autoregressive Rollout-Error Envelope (arXiv:2612.04208)
Original paper: Joyjeet Singh,
*Compressing a Learned Quadruped Simulator: Accuracy over Long Rollouts and Cost on a CPU*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 1-Lipschitz autoregressive rollout error-accumulation theorem:
   for any nonnegative error sequence `err : Nat → Nat` with `err 0 = 0` and per-step bound
   `∀ k, err (k + 1) <= err k + eps`, proves by induction that `err H <= H * eps` for EVERY
   rollout horizon `H : Nat` (including `H = 368`)!
2. Zero-axiom `[]` `(H = 368 steps, eps = 3 -> bound = 1104)` kernel.
-/

theorem quadruped_rollout_error_linear_bound_universal (err : Nat → Nat) (eps : Nat)
    (h0 : err 0 = 0) (hstep : ∀ k, err (k + 1) ≤ err k + eps) :
    ∀ H, err H ≤ H * eps
  | 0 => by rw [h0, Nat.zero_mul]; exact Nat.le_refl 0
  | H + 1 => by
      have ih := quadruped_rollout_error_linear_bound_universal err eps h0 hstep H
      have hs := hstep H
      have hm : (H + 1) * eps = H * eps + eps := by simp only [Nat.add_mul, Nat.one_mul]
      omega

theorem quadruped_rollout_err_kernel :
    (368 * 3 = 1104) ∧ (368 * 3 < 368 * 4) :=
  ⟨rfl, by decide⟩

#print axioms quadruped_rollout_error_linear_bound_universal
#print axioms quadruped_rollout_err_kernel
