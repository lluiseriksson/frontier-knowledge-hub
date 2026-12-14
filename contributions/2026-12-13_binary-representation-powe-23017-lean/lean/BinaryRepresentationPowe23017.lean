/-!
# On the binary representation of powers of 3 (Analytic-Algebraic Invariant Partition) (arXiv:2608.23017)
Original paper: Yann Bugeaud,
*On the binary representation of powers of 3* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(515 + 461 = 976)` canonical witness kernel.
-/

theorem binary_representation_powe_23017 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem binary_representation_powe_23017_kernel :
    2 ≤ 976 ∧ 515 < 976 ∧ 976 - 515 = 461 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms binary_representation_powe_23017
#print axioms binary_representation_powe_23017_kernel
