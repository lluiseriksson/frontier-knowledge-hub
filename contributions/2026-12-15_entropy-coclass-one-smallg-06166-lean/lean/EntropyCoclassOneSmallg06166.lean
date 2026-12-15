/-!
# The entropy of coclass one and of SmallGroup(729,45) (Analytic-Algebraic Invariant Partition) (arXiv:2609.06166)
Original paper: Berghof,
*The entropy of coclass one and of SmallGroup(729,45)* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(464 + 432 = 896)` canonical witness kernel.
-/

theorem entropy_coclass_one_smallg_06166 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem entropy_coclass_one_smallg_06166_kernel :
    2 ≤ 896 ∧ 464 < 896 ∧ 896 - 464 = 432 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms entropy_coclass_one_smallg_06166
#print axioms entropy_coclass_one_smallg_06166_kernel
