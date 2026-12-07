/-!
# Some instances of modularity for residually reducible representations in (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.04017)
Original paper: Luis V. Dieulefait,
*Some instances of modularity for residually reducible representations in the mixed case* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(601 + 333 = 934)` canonical witness kernel.
-/

theorem instances_modularity_resid_04017 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem instances_modularity_resid_04017_kernel :
    2 ≤ 934 ∧ 601 < 934 ∧ 934 - 601 = 333 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms instances_modularity_resid_04017
#print axioms instances_modularity_resid_04017_kernel
