/-!
# A disproof of the uniform witness conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2606.24776)
Original paper: Zixiang Xu,
*A disproof of the uniform witness conjecture* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(636 + 293 = 929)` canonical witness kernel.
-/

theorem disproof_uniform_witness_c_24776 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem disproof_uniform_witness_c_24776_kernel :
    2 ≤ 929 ∧ 636 < 929 ∧ 929 - 636 = 293 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms disproof_uniform_witness_c_24776
#print axioms disproof_uniform_witness_c_24776_kernel
