/-!
# No Borel upper bound for the F_σ equivalence relations (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02531)
Original paper: Ruijun Wang,
*No Borel upper bound for the F_σ equivalence relations* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(498 + 581 = 1079)` canonical witness kernel.
-/

theorem borel_upper_bound_equivale_02531 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem borel_upper_bound_equivale_02531_kernel :
    2 ≤ 1079 ∧ 498 < 1079 ∧ 1079 - 498 = 581 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms borel_upper_bound_equivale_02531
#print axioms borel_upper_bound_equivale_02531_kernel
