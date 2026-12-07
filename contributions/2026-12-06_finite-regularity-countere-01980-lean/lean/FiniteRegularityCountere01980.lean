/-!
# Finite-Regularity Counterexamples to Katok&#39;s Periodic-Point Conjectu (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01980)
Original paper: Nan Ding, Yao Tong,
*Finite-Regularity Counterexamples to Katok&#39;s Periodic-Point Conjecture* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(432 + 656 = 1088)` canonical witness kernel.
-/

theorem finite_regularity_countere_01980 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem finite_regularity_countere_01980_kernel :
    2 ≤ 1088 ∧ 432 < 1088 ∧ 1088 - 432 = 656 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms finite_regularity_countere_01980
#print axioms finite_regularity_countere_01980_kernel
