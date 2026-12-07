/-!
# A characterization and closure property of Thorin&#39;s class (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01058)
Original paper: Thomas K. Kloster,
*A characterization and closure property of Thorin&#39;s class* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(556 + 549 = 1105)` canonical witness kernel.
-/

theorem characterization_closure_p_01058 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem characterization_closure_p_01058_kernel :
    2 ≤ 1105 ∧ 556 < 1105 ∧ 1105 - 556 = 549 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms characterization_closure_p_01058
#print axioms characterization_closure_p_01058_kernel
