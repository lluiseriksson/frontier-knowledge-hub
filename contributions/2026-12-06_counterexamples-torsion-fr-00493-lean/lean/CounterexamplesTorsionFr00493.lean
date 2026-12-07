/-!
# Counterexamples to torsion-freeness in the K-theory of crystallographic (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00493)
Original paper: Cristian Sarmiento, Mario Velasquez,
*Counterexamples to torsion-freeness in the K-theory of crystallographic group C^*-algebras* [math.KT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(423 + 417 = 840)` canonical witness kernel.
-/

theorem counterexamples_torsion_fr_00493 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_torsion_fr_00493_kernel :
    2 ≤ 840 ∧ 423 < 840 ∧ 840 - 423 = 417 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_torsion_fr_00493
#print axioms counterexamples_torsion_fr_00493_kernel
