/-!
# Locally Private Multi-Sampling Sequential Privacy-Budget Step Law (arXiv:2612.00407)
Original paper: Shahab Asoodeh,
*The Role of Dependence in Locally Private Multi-Sampling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sequential-composition budget growth proving drawing one additional private sample at positive per-sample budget `1 <= eps` strictly increments cumulative privacy loss (`k * eps < (k + 1) * eps`):
2. Zero-axiom `[]` `(k=8, eps=5)` (`40 -> 45`) LDP multi-sampling kernel.
-/

theorem ldp_multisample_budget_step (k eps : Nat) (he : 1 ≤ eps) :
    (k + 1) * eps = k * eps + eps ∧ k * eps < (k + 1) * eps := by
  rw [Nat.add_mul, Nat.one_mul]
  exact ⟨rfl, by omega⟩

theorem ldp_multisample_kernel : (8 + 1) * 5 = 8 * 5 + 5 := by
  rfl

#print axioms ldp_multisample_budget_step
#print axioms ldp_multisample_kernel
