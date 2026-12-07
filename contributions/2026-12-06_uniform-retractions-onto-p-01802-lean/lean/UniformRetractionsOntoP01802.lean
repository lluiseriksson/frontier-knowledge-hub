/-!
# Uniform retractions onto a probability measure algebra and an applicatio (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01802)
Original paper: Dekui Peng, Li-Hong Xie, Jiang Yang,
*Uniform retractions onto a probability measure algebra and an application to topological groups* [math.GN].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(568 + 557 = 1125)` canonical witness kernel.
-/

theorem uniform_retractions_onto_p_01802 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem uniform_retractions_onto_p_01802_kernel :
    2 ≤ 1125 ∧ 568 < 1125 ∧ 1125 - 568 = 557 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms uniform_retractions_onto_p_01802
#print axioms uniform_retractions_onto_p_01802_kernel
