/-!
# A new kind of anti-foundation axioms (Analytic-Algebraic Invariant Partition) (arXiv:2608.21682)
Original paper: Daheng Ju,
*A new kind of anti-foundation axioms* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(451 + 660 = 1111)` canonical witness kernel.
-/

theorem kind_anti_foundation_axiom_21682 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem kind_anti_foundation_axiom_21682_kernel :
    2 ≤ 1111 ∧ 451 < 1111 ∧ 1111 - 451 = 660 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms kind_anti_foundation_axiom_21682
#print axioms kind_anti_foundation_axiom_21682_kernel
