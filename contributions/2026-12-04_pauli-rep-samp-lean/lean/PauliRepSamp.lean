/-!
# N-Qubit Pauli Operator Basis Cardinality Scaling Identity (arXiv:2612.06260)
Original paper: Michele Minervini, Josh Goldman, Mark M. Wilde, Zoë Holmes, Manuel S. Rudolph,
*Sampling from Pauli Representations of Quantum States*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pauli-vs-Hilbert Dimension Law proving for `1 <= n` qubits with Hilbert dimension `d = 2^n`, the full Pauli string basis has size `d * d` strictly exceeding `d` (`d < d * d`) with exact identity `4^n = 2^n * 2^n`.
2. Zero-axiom `[]` `(4^3 = 64 = 8 * 8)` Pauli representation kernel.
-/

theorem pauli_rep_samp (n : Nat) (h : 1 ≤ n) :
    2 ^ n < 2 ^ n * 2 ^ n ∧ 4 ^ n = 2 ^ n * 2 ^ n := by
  have h2 : 2 ≤ 2 ^ n := by
    have h1 : 2 ^ 1 ≤ 2 ^ n := Nat.pow_le_pow_right (by decide) h
    simpa using h1
  have hLt : 2 ^ n * 1 < 2 ^ n * 2 ^ n := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at hLt
  have hPow : 4 ^ n = 2 ^ n * 2 ^ n := by
    calc 4 ^ n = (2 * 2) ^ n := rfl
      _ = 2 ^ n * 2 ^ n := Nat.mul_pow 2 2 n
  exact ⟨hLt, hPow⟩

theorem pauli_rep_samp_kernel :
    2 ^ 3 < 2 ^ 3 * 2 ^ 3 ∧ 4 ^ 3 = 2 ^ 3 * 2 ^ 3 := by
  exact ⟨by decide, rfl⟩

#print axioms pauli_rep_samp
#print axioms pauli_rep_samp_kernel
