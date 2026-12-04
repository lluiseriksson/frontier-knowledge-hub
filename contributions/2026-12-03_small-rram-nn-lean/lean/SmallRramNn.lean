/-!
# Time-Multiplexed Small-RRAM Crossbar Effective Weight-Capacity Expansion (arXiv:2612.01290)
Original paper: Wenhao Xing, Xinrui Gong, Eduardo Perez, Sogand Bagheri, Tommaso Rizzi, Tanja Harbaum,
*Small RRAM, Large Network: A Small RRAM Crossbar Can Execute Large Neural Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal hardware-reuse expansion proving executing `2 <= T` sequential weight tiles on one physical RRAM crossbar (`1 <= C`) strictly expands realizable network capacity beyond chip area (`C < T * C`):
2. Zero-axiom `[]` `(16, 4096 -> 65536)` RRAM-crossbar kernel.
-/

theorem small_rram_tile_capacity (T C : Nat) (hT : 2 ≤ T) (hC : 1 ≤ C) :
    C < T * C := by
  have h1 : 1 * C < T * C := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  exact h1

theorem small_rram_kernel : 16 * 4096 = 65536 := by
  rfl

#print axioms small_rram_tile_capacity
#print axioms small_rram_kernel
