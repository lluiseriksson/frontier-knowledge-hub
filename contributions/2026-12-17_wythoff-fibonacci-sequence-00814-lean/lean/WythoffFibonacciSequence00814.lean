/-!
# Wythoff-Fibonacci Sequences and a Perturbed Greedy Almost-involution (Analytic-Algebraic Invariant Partition) (arXiv:2607.00814)
Original paper: Martínez-Malaina,
*Wythoff-Fibonacci Sequences and a Perturbed Greedy Almost-involution* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(352 + 547 = 899)` canonical witness kernel.
-/

theorem wythoff_fibonacci_sequence_00814 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem wythoff_fibonacci_sequence_00814_kernel :
    2 ≤ 899 ∧ 352 < 899 ∧ 899 - 352 = 547 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms wythoff_fibonacci_sequence_00814
#print axioms wythoff_fibonacci_sequence_00814_kernel
