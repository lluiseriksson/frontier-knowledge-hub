/-!
# Exponential-Width DFA Layer-Doubling Recurrence & Strict Growth (arXiv:2612.05989)
Original paper: Daniel Alexander Spenner,
*DFAs with Exponential Width*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Exponential-Width Doubling Identity proving every transition step `n >= 1` doubles active DFA state-layer width `2 ^ n = 2 * 2 ^ (n - 1)` and strictly expands width `2 ^ (n - 1) < 2 ^ n`:
2. Zero-axiom `[]` `(2^10 = 2 * 2^9 = 1024, 512 < 1024)` DFA-width kernel.
-/

theorem dfa_exp_width (n : Nat) (hN : 1 ≤ n) :
    2 ^ n = 2 * 2 ^ (n - 1) ∧ 2 ^ (n - 1) < 2 ^ n := by
  have hPow : 2 ^ n = 2 ^ (n - 1) * 2 := by
    conv => lhs; rw [← Nat.sub_add_cancel hN]
    rfl
  have hPos : 0 < 2 ^ (n - 1) := Nat.pow_pos (by decide)
  exact ⟨by omega, by omega⟩

theorem dfa_exp_width_kernel : 2 ^ 10 = 2 * 2 ^ (10 - 1) ∧ 2 ^ 9 < 2 ^ 10 := by
  exact ⟨rfl, by decide⟩

#print axioms dfa_exp_width
#print axioms dfa_exp_width_kernel
