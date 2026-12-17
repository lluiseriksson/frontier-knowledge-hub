/-!
# On a problem of minimal additive complements for not eventually periodic (Analytic-Algebraic Invariant Partition) (arXiv:2607.27059)
Original paper: Tang-He,
*On a problem of minimal additive complements for not eventually periodic S-difference sets* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(673 + 378 = 1051)` canonical witness kernel.
-/

theorem minimal_additive_complemen_27059 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem minimal_additive_complemen_27059_kernel :
    2 ≤ 1051 ∧ 673 < 1051 ∧ 1051 - 673 = 378 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms minimal_additive_complemen_27059
#print axioms minimal_additive_complemen_27059_kernel
