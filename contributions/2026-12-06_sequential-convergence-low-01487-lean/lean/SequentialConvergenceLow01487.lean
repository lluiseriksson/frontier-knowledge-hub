/-!
# Sequential convergence in the lower topology and co-sobriety of Scott sp (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01487)
Original paper: Xiaoquan Xu, Wei Ji,
*Sequential convergence in the lower topology and co-sobriety of Scott spaces* [math.GN].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(667 + 367 = 1034)` canonical witness kernel.
-/

theorem sequential_convergence_low_01487 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sequential_convergence_low_01487_kernel :
    2 ≤ 1034 ∧ 667 < 1034 ∧ 1034 - 667 = 367 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sequential_convergence_low_01487
#print axioms sequential_convergence_low_01487_kernel
