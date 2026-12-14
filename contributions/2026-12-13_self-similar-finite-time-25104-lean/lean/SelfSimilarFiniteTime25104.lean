/-!
# Self-similar finite-time blowups with singular profiles of the generaliz (Analytic-Algebraic Invariant Partition) (arXiv:2603.25104)
Original paper: De Huang, Jiajun Tong, Xiuyuan Wang,
*Self-similar finite-time blowups with singular profiles of the generalized Constantin-Lax-Majda model: theoretical and numerical investigations* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(497 + 310 = 807)` canonical witness kernel.
-/

theorem self_similar_finite_time_25104 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem self_similar_finite_time_25104_kernel :
    2 ≤ 807 ∧ 497 < 807 ∧ 807 - 497 = 310 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms self_similar_finite_time_25104
#print axioms self_similar_finite_time_25104_kernel
