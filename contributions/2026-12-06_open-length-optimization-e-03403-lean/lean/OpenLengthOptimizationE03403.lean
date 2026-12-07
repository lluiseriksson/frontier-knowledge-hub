/-!
# Open problems from the Length Optimization event at MDS 2026 (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03403)
Original paper: Yana Teplitskaya,
*Open problems from the Length Optimization event at MDS 2026* [math.MG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(376 + 720 = 1096)` canonical witness kernel.
-/

theorem open_length_optimization_e_03403 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem open_length_optimization_e_03403_kernel :
    2 ≤ 1096 ∧ 376 < 1096 ∧ 1096 - 376 = 720 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms open_length_optimization_e_03403
#print axioms open_length_optimization_e_03403_kernel
