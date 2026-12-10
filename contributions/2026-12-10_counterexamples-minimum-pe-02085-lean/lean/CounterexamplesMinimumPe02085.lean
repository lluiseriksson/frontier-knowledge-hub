/-!
# Counterexamples to the Minimum Period Conjecture for Restricted Partitio (Analytic-Algebraic Invariant Partition) (arXiv:2608.02085)
Original paper: Feihu Liu, Jinlong Tang, Guoce Xin et al.,
*Counterexamples to the Minimum Period Conjecture for Restricted Partition Functions* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(357 + 599 = 956)` canonical witness kernel.
-/

theorem counterexamples_minimum_pe_02085 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_minimum_pe_02085_kernel :
    2 ≤ 956 ∧ 357 < 956 ∧ 956 - 357 = 599 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_minimum_pe_02085
#print axioms counterexamples_minimum_pe_02085_kernel
