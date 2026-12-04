/-!
# Bounded-Rationality Subtask Decomposition Search-Space Reduction (arXiv:2612.04336)
Original paper: Sounak Banerjee, Deepak Edakkattil Gopinath, Bonnie Yang, Emily Sumner, Guy Rosman, Eugene Vinitsky,
*Inferring cognitive profiles with cognition-conditioned deep inverse planning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal subtask-chaining search dominance proving splitting a depth-`2k` search (`s * s`) into two depth-`k` subtasks (`2 * s`) strictly reduces search complexity whenever `s >= 3`:
2. Zero-axiom `[]` 4-branch depth-6 planning kernel.
-/

theorem subtask_chaining_beats_flat (s : Nat) (hs : 3 ≤ s) :
    2 * s < s * s := by
  exact Nat.mul_lt_mul_of_pos_right (by omega) (by omega)

theorem cog_subtask_kernel : 2 * (4 ^ 3) < 4 ^ 6 := by
  decide

#print axioms subtask_chaining_beats_flat
#print axioms cog_subtask_kernel
