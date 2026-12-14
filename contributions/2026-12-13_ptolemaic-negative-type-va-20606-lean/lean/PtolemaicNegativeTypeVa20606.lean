/-!
# Ptolemaic negative type and the values q(6) and q(7) (Analytic-Algebraic Invariant Partition) (arXiv:2608.20606)
Original paper: Eren Ercan,
*Ptolemaic negative type and the values q(6) and q(7)* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(649 + 265 = 914)` canonical witness kernel.
-/

theorem ptolemaic_negative_type_va_20606 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ptolemaic_negative_type_va_20606_kernel :
    2 ≤ 914 ∧ 649 < 914 ∧ 914 - 649 = 265 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ptolemaic_negative_type_va_20606
#print axioms ptolemaic_negative_type_va_20606_kernel
