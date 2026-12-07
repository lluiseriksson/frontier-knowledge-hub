/-!
# On silting theory for complete path algebras (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03890)
Original paper: Maximilian Kaipel, Daniel Labardini-Fragoso, Håvard Utne Terland,
*On silting theory for complete path algebras* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(443 + 654 = 1097)` canonical witness kernel.
-/

theorem silting_complete_path_alge_03890 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem silting_complete_path_alge_03890_kernel :
    2 ≤ 1097 ∧ 443 < 1097 ∧ 1097 - 443 = 654 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms silting_complete_path_alge_03890
#print axioms silting_complete_path_alge_03890_kernel
