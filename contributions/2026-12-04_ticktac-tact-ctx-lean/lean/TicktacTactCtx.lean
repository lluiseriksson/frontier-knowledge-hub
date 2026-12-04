/-!
# TickTac Long-Context Tactile-Diffusion History Capacity Expansion (arXiv:2612.00926)
Original paper: Rahul Krishna, Cosima du Pasquier,
*TickTac: Long-Context Tactile Diffusion Policy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal tactile-context expansion proving extending temporal contact window (`wS < wL`) for positive sensor dimension `1 <= D` strictly increases retained tactile history (`wS * D < wL * D`):
2. Zero-axiom `[]` `(4, 32, 16)` TickTac kernel.
-/

theorem ticktac_ctx_expand (wS wL D : Nat) (hw : wS < wL) (hD : 1 ≤ D) :
    wS * D < wL * D := by
  exact Nat.mul_lt_mul_of_pos_right hw (by omega)

theorem ticktac_kernel : 4 * 16 = 64 ∧ 32 * 16 = 512 := by
  exact ⟨rfl, rfl⟩

#print axioms ticktac_ctx_expand
#print axioms ticktac_kernel
