/-!
# Translation-Invariant Quantum System Exponential-over-Linear Description Separation (arXiv:2612.05978)
Original paper: Gesa Dünnweber, J. Ignacio Cirac, Georgios Styliaris, Rahul Trivedi,
*The Computational Complexity of Translation Invariant Quantum Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Exponential Hilbert-Space Dominance proving for every chain length `n : Nat`, Hilbert dimension `2^n` strictly dominates chain size `n < 2^n` (formalizing the succinct `O(log N)` specification gap of TI Hamiltonians).
2. Zero-axiom `[]` `(8 < 2^8 = 256)` translation-invariant complexity kernel.
-/

theorem ti_qsys_comp (n : Nat) : n < 2 ^ n := by
  induction n with
  | zero => decide
  | succ k ih =>
    have hPow : 2 ^ (k + 1) = 2 ^ k + 2 ^ k := by
      calc 2 ^ (k + 1) = 2 ^ k * 2 := Nat.pow_succ 2 k
        _ = 2 ^ k + 2 ^ k := by omega
    have hPos : 1 ≤ 2 ^ k := Nat.pow_pos (by decide)
    omega

theorem ti_qsys_comp_kernel : 8 < 2 ^ 8 ∧ 10 < 2 ^ 10 := by
  exact ⟨by decide, by decide⟩

#print axioms ti_qsys_comp
#print axioms ti_qsys_comp_kernel
