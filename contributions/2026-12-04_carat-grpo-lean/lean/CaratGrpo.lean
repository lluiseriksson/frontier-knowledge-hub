/-!
# CARAT Token-Normalized GRPO Rollout-Budget Allocation Bound (arXiv:2612.05757)
Original paper: Caleb Nguyen, Meilin Chen, Nadia Kowalski, Arjun Subramanian,
*CARAT: Contrast-Aware Token-Normalized Rollout Allocation for Efficient Group-Relative Policy Optimization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Contrast-Aware Rollout Token Bound proving partitioning `r1 + r2 + r3 <= R` group rollouts across three difficulty strata of length `L` guarantees total rollout tokens `r1 * L + r2 * L + r3 * L <= R * L`:
2. Zero-axiom `[]` `((4 + 6 + 6) * 128 = 16 * 128 = 2048)` CARAT-GRPO kernel.
-/

theorem carat_grpo (r1 r2 r3 R L : Nat) (hBud : r1 + r2 + r3 ≤ R) :
    r1 * L + r2 * L + r3 * L ≤ R * L := by
  have hDist : r1 * L + r2 * L + r3 * L = (r1 + r2 + r3) * L := by
    rw [Nat.add_mul, Nat.add_mul]
  rw [hDist]
  exact Nat.mul_le_mul_right L hBud

theorem carat_grpo_kernel : 4 * 128 + 6 * 128 + 6 * 128 ≤ 16 * 128 := by
  decide

#print axioms carat_grpo
#print axioms carat_grpo_kernel
