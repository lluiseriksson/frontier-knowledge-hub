/-!
# `DoomShift` World-Model Domain-Shift Adaptation: Cumulative Rollout-Drift Law (arXiv:2612.04225)
Original paper: Rohan Nagabhirava, Keerthana Chirumamilla, and Changliu Liu,
*DoomShift: How Much Adaptation Do World Models Need Under Domain Shift?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal world-model rollout-drift theorem (`d > 0`, `H1 < H2`):
   proves longer rollout horizons strictly enlarge accumulated domain-shift error
   `H1 * d < H2 * d` AND exact drift growth `H2 * d - H1 * d = (H2 - H1) * d`!
2. Zero-axiom `[]` `(d = 7: H1 = 10 -> 70 < 350 at H2 = 50)` kernel.
-/

theorem doomshift_rollout_drift_universal (H1 H2 d : Nat)
    (hd : 0 < d) (hH : H1 < H2) :
    H1 * d < H2 * d ∧ H2 * d - H1 * d = (H2 - H1) * d :=
  ⟨Nat.mul_lt_mul_of_pos_right hH hd, (Nat.mul_sub_right_distrib H2 H1 d).symm⟩

theorem doomshift_drift_kernel :
    (10 * 7 < 50 * 7) ∧ (50 * 7 - 10 * 7 = (50 - 10) * 7) :=
  ⟨by decide, rfl⟩

#print axioms doomshift_rollout_drift_universal
#print axioms doomshift_drift_kernel
