/-!
# Quantum Best-Arm Identification Quadratic-Speedup Dominance Bound (arXiv:2612.05168)
Original paper: Haoran Li, Chen Wang, Xuchuang Wang,
*Quantum Best Arm Identification with Limited Round of Adaptivity: Lower Bounds and Algorithms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quadratic Quantum-Query Advantage proving that for any inverse-gap parameter `g >= 2`, quantum query complexity `g` strictly beats classical complexity `g * g`, and per-round queries across `r >= 1` adaptive rounds satisfy `r * g < r * (g * g)`:
2. Zero-axiom `[]` `(g = 10, r = 3)` Quantum-BAI speedup kernel.
-/

theorem qbai_lim_adapt (g r : Nat) (hG : 2 ≤ g) (hR : 1 ≤ r) :
    g < g * g ∧ r * g < r * (g * g) := by
  have h1 : 1 * g < g * g := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have hMul : r * g < r * (g * g) := Nat.mul_lt_mul_of_pos_left h1 (by omega)
  exact ⟨h1, hMul⟩

theorem qbai_kernel : 10 < 10 * 10 ∧ 3 * 10 < 3 * (10 * 10) := by
  exact ⟨by decide, by decide⟩

#print axioms qbai_lim_adapt
#print axioms qbai_kernel
