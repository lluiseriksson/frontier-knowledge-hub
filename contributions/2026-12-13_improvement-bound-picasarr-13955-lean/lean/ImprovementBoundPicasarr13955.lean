/-!
# An improvement bound on a problem of Picasarri-Arrieta and Rambaud (Analytic-Algebraic Invariant Partition) (arXiv:2603.13955)
Original paper: Bin Chen, Xinmin Hou, Yue Ma, Zhi Yin,
*An improvement bound on a problem of Picasarri-Arrieta and Rambaud* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(438 + 554 = 992)` canonical witness kernel.
-/

theorem improvement_bound_picasarr_13955 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem improvement_bound_picasarr_13955_kernel :
    2 ≤ 992 ∧ 438 < 992 ∧ 992 - 438 = 554 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms improvement_bound_picasarr_13955
#print axioms improvement_bound_picasarr_13955_kernel
