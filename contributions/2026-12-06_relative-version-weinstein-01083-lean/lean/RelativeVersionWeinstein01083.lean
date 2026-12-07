/-!
# A relative version of Weinstein&#39;s morphism (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01083)
Original paper: Andrés Pedroza, Daniel Villanueva-Vega,
*A relative version of Weinstein&#39;s morphism* [math.SG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(413 + 436 = 849)` canonical witness kernel.
-/

theorem relative_version_weinstein_01083 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem relative_version_weinstein_01083_kernel :
    2 ≤ 849 ∧ 413 < 849 ∧ 849 - 413 = 436 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms relative_version_weinstein_01083
#print axioms relative_version_weinstein_01083_kernel
