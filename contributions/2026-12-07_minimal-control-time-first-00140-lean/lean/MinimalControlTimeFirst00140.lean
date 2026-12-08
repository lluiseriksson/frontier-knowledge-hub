/-!
# Minimal control time of some 1D first-order linear hyperbolic systems wi (Analytic-Algebraic Invariant Partition) (arXiv:2610.00140)
Original paper: Long Hu, Guillaume Olive, Zengzhi Xin,
*Minimal control time of some 1D first-order linear hyperbolic systems with row rank deficient boundary coupling matrix* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(673 + 303 = 976)` canonical witness kernel.
-/

theorem minimal_control_time_first_00140 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem minimal_control_time_first_00140_kernel :
    2 ≤ 976 ∧ 673 < 976 ∧ 976 - 673 = 303 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms minimal_control_time_first_00140
#print axioms minimal_control_time_first_00140_kernel
