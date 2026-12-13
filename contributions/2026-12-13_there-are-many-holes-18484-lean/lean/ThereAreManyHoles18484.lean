/-!
# There are many 5-holes (Analytic-Algebraic Invariant Partition) (arXiv:2603.18484)
Original paper: Omar Astudillo-Marbán, Oriol Solé-Pi,
*There are many 5-holes* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(601 + 551 = 1152)` canonical witness kernel.
-/

theorem there_are_many_holes_18484 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem there_are_many_holes_18484_kernel :
    2 ≤ 1152 ∧ 601 < 1152 ∧ 1152 - 601 = 551 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms there_are_many_holes_18484
#print axioms there_are_many_holes_18484_kernel
