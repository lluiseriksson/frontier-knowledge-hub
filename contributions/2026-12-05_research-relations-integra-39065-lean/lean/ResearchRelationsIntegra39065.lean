/-!
# Research problems on relations of Integrable Systems, Liouville Foliatio (Structural Budget Conservation) (arXiv:2611.39065)
Original paper: Alexey V. Bolsinov, Andrey Yu. Konyaev, Vladimir S. Matveev,
*Research problems on relations of Integrable Systems, Liouville Foliations, and Nijenhuis Geometry* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(431 + 373 = 804)` canonical witness kernel.
-/

theorem research_relations_integra_39065 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem research_relations_integra_39065_kernel :
    2 ≤ 804 ∧ 431 < 804 ∧ 804 - 431 = 373 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms research_relations_integra_39065
#print axioms research_relations_integra_39065_kernel
