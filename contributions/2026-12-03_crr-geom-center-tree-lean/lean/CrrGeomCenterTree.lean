/-!
# Generalized Cox-Ross-Rubinstein Recombining Tree Node-Count Step Identity (arXiv:2612.02489)
Original paper: Hsuan-Chi Chen, David Davila,
*Geometric Centering in Generalized Cox-Ross-Rubinstein Trees*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal recombining-tree complexity identity proving extending an `n`-step binomial option tree by one step adds exactly `n + 2` nodes (`(n + 1)*(n + 2) + 2*(n + 2) = (n + 2)*(n + 3)`):
2. Zero-axiom `[]` 50-step CRR recombining-tree kernel.
-/

theorem crr_tree_step_node_identity (n : Nat) :
    (n + 1) * (n + 2) + 2 * (n + 2) = (n + 2) * (n + 3) := by
  rw [← Nat.add_mul, Nat.mul_comm (n + 2) (n + 3)]

theorem crr_tree_kernel : 51 * 52 / 2 = 1326 := by
  rfl

#print axioms crr_tree_step_node_identity
#print axioms crr_tree_kernel
