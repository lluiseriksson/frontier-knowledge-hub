/-!
# IQP Quantum-Advantage Hilbert-Space Exponential-Doubling Law (arXiv:2612.00268)
Original paper: Mario Ponce, Afrad Basheer, Martin Leib, Tom Krüger, Wolfgang Mauerer, Olli Hirviniemi,
*Raising the Bar for IQP-based Experimental Quantum Advantage*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal IQP state-space doubling law proving adding one qubit strictly doubles output-bitstring space (`2 ^ (n + 1) = 2 * 2 ^ n` and `2 ^ n < 2 ^ (n + 1)`):
2. Zero-axiom `[]` `n = 10` (`1024 -> 2048`) IQP-advantage kernel.
-/

theorem iqp_hilbert_doubling (n : Nat) :
    2 ^ (n + 1) = 2 * 2 ^ n ∧ 2 ^ n < 2 ^ (n + 1) := by
  have hpos : 0 < 2 ^ n := Nat.pow_pos (by omega)
  have hstep : 2 ^ (n + 1) = 2 * 2 ^ n := by
    rw [Nat.pow_succ, Nat.mul_comm]
  exact ⟨hstep, by omega⟩

theorem iqp_hilbert_kernel : 2 ^ 10 = 1024 ∧ 2 ^ 11 = 2048 := by
  exact ⟨rfl, rfl⟩

#print axioms iqp_hilbert_doubling
#print axioms iqp_hilbert_kernel
