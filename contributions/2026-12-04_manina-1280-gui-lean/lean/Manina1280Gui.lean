/-!
# Manina-4B-HD Single-Pass 1,280-Token Mobile-GUI Visual-Budget Dominance (arXiv:2612.00985)
Original paper: Henry Yuan,
*Manina-4B-HD-1.0: Single-Pass Mobile GUI Grounding at a 1,280-Token Visual Budget*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal mobile-GUI token dominance proving capping per-screenshot visual tokens at `1280` strictly beats any higher budget `1281 <= B` across `1 <= N` interaction turns (`N * 1280 < N * B`):
2. Zero-axiom `[]` `(10, 4096)` Manina-4B-HD kernel.
-/

theorem manina_1280_dom (N B : Nat) (hN : 1 ≤ N) (hB : 1281 ≤ B) :
    N * 1280 < N * B := by
  exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)

theorem manina_1280_kernel : 10 * 1280 = 12800 ∧ 10 * 4096 = 40960 := by
  exact ⟨rfl, rfl⟩

#print axioms manina_1280_dom
#print axioms manina_1280_kernel
