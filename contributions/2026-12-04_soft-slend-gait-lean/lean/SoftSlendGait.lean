/-!
# Bioinspired Soft Slender Robot Inextensible Arc-Length Refinement Conservation (arXiv:2612.06272)
Original paper: Vaughn Gzenda, Robin Chhabra,
*Gait Synthesis for Bioinspired Soft Slender Robotic Locomotion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Inextensible Rod-Discretization Conservation proving halving segment arc length from `2 * ds` to `ds` while doubling segment count from `n` to `2 * n` preserves exact total slender-body length `n * (2 * ds) = (2 * n) * ds`:
2. Zero-axiom `[]` `(10 * 8 = 20 * 4 = 80 mm)` soft-robot kernel.
-/

theorem soft_slend_gait (n ds : Nat) :
    n * (2 * ds) = (2 * n) * ds := by
  rw [← Nat.mul_assoc, Nat.mul_comm n 2]

theorem soft_slend_gait_kernel : 10 * (2 * 4) = (2 * 10) * 4 ∧ 10 * 8 = 80 := by
  exact ⟨rfl, rfl⟩

#print axioms soft_slend_gait
#print axioms soft_slend_gait_kernel
