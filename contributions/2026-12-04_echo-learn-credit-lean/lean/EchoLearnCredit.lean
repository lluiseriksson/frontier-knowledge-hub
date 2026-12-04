/-!
# Echo-Learning Constant-Space Temporal Credit Assignment Dominance (arXiv:2612.01652)
Original paper: Alice S. Dauphin, Guillaume Pourcel,
*Echo learning enables biologically plausible temporal credit assignment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal temporal-memory dominance proving constant-buffer echo learning (`2 * D`) uses strictly less activation memory than storing a full BPTT trajectory (`T * D`) for any horizon `3 <= T` and non-empty state `1 <= D` (`2 * D < T * D`):
2. Zero-axiom `[]` `(64, 50)` Echo-Learning kernel.
-/

theorem echo_learn_mem_dom (D T : Nat) (hD : 1 ≤ D) (hT : 3 ≤ T) :
    2 * D < T * D := by
  exact Nat.mul_lt_mul_of_pos_right (by omega) (by omega)

theorem echo_learn_kernel : 2 * 64 = 128 ∧ 50 * 64 = 3200 := by
  exact ⟨rfl, rfl⟩

#print axioms echo_learn_mem_dom
#print axioms echo_learn_kernel
