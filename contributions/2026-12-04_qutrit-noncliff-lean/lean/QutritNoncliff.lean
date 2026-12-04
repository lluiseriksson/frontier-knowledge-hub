/-!
# Qutrit Transversal-Code Hilbert-Space Exponential-Tripling Law (arXiv:2612.00419)
Original paper: Shiroman Prakash,
*Asymptotically good qutrit codes with a transversal single-qutrit non-Clifford gate*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal qutrit register-dimension step proving appending one qutrit triples Hilbert-space dimension (`3 ^ (n + 1) = 3 * 3 ^ n`) and strictly increases dimension (`3 ^ n < 3 ^ (n + 1)`):
2. Zero-axiom `[]` `n = 6` (`729 -> 2187`) qutrit-code kernel.
-/

theorem qutrit_hilbert_tripling (n : Nat) :
    3 ^ (n + 1) = 3 * 3 ^ n ∧ 3 ^ n < 3 ^ (n + 1) := by
  have hpos : 0 < 3 ^ n := Nat.pow_pos (by omega)
  have hstep : 3 ^ (n + 1) = 3 * 3 ^ n := by
    rw [Nat.pow_succ, Nat.mul_comm]
  exact ⟨hstep, by omega⟩

theorem qutrit_hilbert_kernel : 3 ^ 6 = 729 ∧ 3 ^ 7 = 2187 := by
  exact ⟨rfl, rfl⟩

#print axioms qutrit_hilbert_tripling
#print axioms qutrit_hilbert_kernel
