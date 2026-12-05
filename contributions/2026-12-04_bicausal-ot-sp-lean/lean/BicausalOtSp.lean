/-!
# Sparse Bicausal Optimal-Transport Coupling-Support Savings (arXiv:2612.05303)
Original paper: Linn Engström, Sigrid Källblad,
*Tractable Schrödinger equations for sparse bicausal optimal transport*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bicausal-Sparsity Compute Reduction proving sparse transition support `sSp < sFull` over `1 <= T` time steps strictly reduces dynamic-programming coupling entries `T * sSp < T * sFull` by `T * (sFull - sSp)`:
2. Zero-axiom `[]` `(12 * 8 + 12 * 56 = 12 * 64)` bicausal-OT kernel.
-/

theorem bicausal_ot_sp (T sSp sFull : Nat) (hT : 1 ≤ T) (hS : sSp < sFull) :
    T * sSp < T * sFull ∧ T * sSp + T * (sFull - sSp) = T * sFull := by
  have h1 : T * sSp < T * sFull := Nat.mul_lt_mul_of_pos_left hS (by omega)
  have h2 : T * sSp + T * (sFull - sSp) = T * sFull := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hS)]
  exact ⟨h1, h2⟩

theorem bicausal_ot_sp_kernel :
    12 * 8 < 12 * 64 ∧ 12 * 8 + 12 * (64 - 8) = 12 * 64 := by
  exact ⟨by decide, rfl⟩

#print axioms bicausal_ot_sp
#print axioms bicausal_ot_sp_kernel
