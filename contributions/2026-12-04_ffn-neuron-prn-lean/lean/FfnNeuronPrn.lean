/-!
# LLM FFN Neuron-Pruning Up-Down Parameter Footprint Reduction (arXiv:2612.05711)
Original paper: Jose I. Mestre, Alberto Fernández-Hernández, Cristian Pérez-Corral, Vicent Navarro Arroyo, Manuel F. Dolz, Enrique S. Quintana-Ortí,
*Remove, Compensate, Fold or Factorize? Benchmarking FFN Neuron Pruning in LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FFN Parameter Reduction proving pruning intermediate width `dP < dF` on hidden dimension `h >= 1` strictly cuts two-projection FFN weights `2 * h * dP < 2 * h * dF` by exact `2 * h * (dF - dP)`:
2. Zero-axiom `[]` `(2 * 4096 * 8192 < 2 * 4096 * 11008)` FFN-pruning kernel.
-/

theorem ffn_neuron_prn (h dP dF : Nat) (hPos : 1 ≤ h) (hPr : dP < dF) :
    2 * h * dP < 2 * h * dF ∧ 2 * h * dP + 2 * h * (dF - dP) = 2 * h * dF := by
  have h1 : 2 * h * dP < 2 * h * dF := Nat.mul_lt_mul_of_pos_left hPr (by omega)
  have h2 : 2 * h * dP + 2 * h * (dF - dP) = 2 * h * dF := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hPr)]
  exact ⟨h1, h2⟩

theorem ffn_neuron_prn_kernel :
    2 * 4096 * 8192 < 2 * 4096 * 11008 ∧
    2 * 4096 * 8192 + 2 * 4096 * (11008 - 8192) = 2 * 4096 * 11008 := by
  exact ⟨by decide, rfl⟩

#print axioms ffn_neuron_prn
#print axioms ffn_neuron_prn_kernel
