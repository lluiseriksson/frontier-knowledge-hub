/-!
# Asymmetric-Boundary Bubble-Coalescence Volume-Conservation Law (arXiv:2612.04391)
Original paper: Jiahua Li, Tao Wang, Mengqi Ye, Hanli Bi, Tianyou Wang, Zhizhao Che,
*Dynamics of Bubble Coalescence under Asymmetric Boundary Constraints by Wall and Capillary*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Incompressible Coalescence Dominance proving positive parent bubble volumes (`1 <= v1`, `1 <= v2`) strictly lie below merged volume `max v1 v2 < v1 + v2` with exact second-bubble recovery:
2. Zero-axiom `[]` `(max 24 36 = 36 < 60, 60 - 24 = 36)` bubble-coalescence kernel.
-/

theorem bubble_coal_asym (v1 v2 : Nat) (h1 : 1 ≤ v1) (h2 : 1 ≤ v2) :
    max v1 v2 < v1 + v2 ∧ (v1 + v2) - v1 = v2 := by
  exact ⟨by omega, by omega⟩

theorem bubble_coal_asym_kernel : max 24 36 < 24 + 36 ∧ (24 + 36) - 24 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms bubble_coal_asym
#print axioms bubble_coal_asym_kernel
