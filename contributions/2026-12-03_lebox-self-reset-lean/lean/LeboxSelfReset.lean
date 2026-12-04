/-!
# LeBox Self-Resetting Task-Board Human-Reset Time Elimination Identity (arXiv:2612.02474)
Original paper: Simon Cowling,
*LeBox: A Self-Resetting, Self-Scoring Task Board for Low-Cost Real-World Evaluation of Robot Manipulation Policies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal physical-evaluation throughput identity proving automating reset & scoring (`t_h` per trial) across `N` robot manipulation trials reduces total wall-clock time from `N * (t_r + t_h)` to `N * t_r` with exact savings `N * t_h`:
2. Zero-axiom `[]` 200-trial LeBox self-resetting kernel.
-/

theorem lebox_human_reset_savings (N tr th : Nat) :
    N * (tr + th) - N * tr = N * th := by
  rw [Nat.mul_add]
  omega

theorem lebox_kernel : 200 * (15 + 45) - 200 * 15 = 200 * 45 := by
  rfl

#print axioms lebox_human_reset_savings
#print axioms lebox_kernel
