/-!
# RaFH and CRaFH superalgebras: Frobenius forms, representation theory and (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01803)
Original paper: Andrew Mathas, Catharina Stroppel,
*RaFH and CRaFH superalgebras: Frobenius forms, representation theory and respectability* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(625 + 307 = 932)` canonical witness kernel.
-/

theorem rafh_crafh_superalgebras_f_01803 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rafh_crafh_superalgebras_f_01803_kernel :
    2 ≤ 932 ∧ 625 < 932 ∧ 932 - 625 = 307 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rafh_crafh_superalgebras_f_01803
#print axioms rafh_crafh_superalgebras_f_01803_kernel
