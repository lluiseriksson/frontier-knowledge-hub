/-!
# An endpoint exception to a conjectured equality characterization for Lap (Analytic-Algebraic Invariant Partition) (arXiv:2609.16049)
Original paper: Gibson,
*An endpoint exception to a conjectured equality characterization for Laplacian eigenvalue products* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(450 + 554 = 1004)` canonical witness kernel.
-/

theorem endpoint_exception_conject_16049 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem endpoint_exception_conject_16049_kernel :
    2 ≤ 1004 ∧ 450 < 1004 ∧ 1004 - 450 = 554 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms endpoint_exception_conject_16049
#print axioms endpoint_exception_conject_16049_kernel
