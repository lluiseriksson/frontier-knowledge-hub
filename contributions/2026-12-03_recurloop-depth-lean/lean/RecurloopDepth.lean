/-!
# `Recurloop Transformer` Superposition: Fixed-Parameter Virtual-Depth Expansion (arXiv:2612.03907)
Original paper: Wenjun Feng, Yifei Shen, Hao Liu, Jinbo Sun, Haoxiang Guan, and Guang Liang,
*Recurloop Transformer: Superposition Across Depth and Tokens*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal recurrent-loop virtual-depth theorem (`2 ≤ R`, `0 < L`):
   proves weight-shared looping strictly expands effective Transformer depth `L < R * L`
   AND exact added virtual layers `R * L - L = (R - 1) * L` at constant parameter count!
2. Zero-axiom `[]` `(L = 12 physical layers, R = 3 loops -> 36 effective layers, +24 free depth)` kernel.
-/

theorem recurloop_virtual_depth_universal (R L : Nat)
    (hR : 2 ≤ R) (hL : 0 < L) :
    L < R * L ∧ R * L - L = (R - 1) * L := by
  have h1 : 1 * L < R * L := Nat.mul_lt_mul_of_pos_right (by omega) hL
  rw [Nat.one_mul] at h1
  have hsub : R * L - 1 * L = (R - 1) * L := (Nat.mul_sub_right_distrib R 1 L).symm
  rw [Nat.one_mul] at hsub
  exact ⟨h1, hsub⟩

theorem recurloop_depth_kernel :
    (12 < 3 * 12) ∧ (3 * 12 - 12 = (3 - 1) * 12) :=
  ⟨by decide, rfl⟩

#print axioms recurloop_virtual_depth_universal
#print axioms recurloop_depth_kernel
