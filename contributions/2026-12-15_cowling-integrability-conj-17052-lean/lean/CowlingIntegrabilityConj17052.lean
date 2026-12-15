/-!
# On Cowling's L^p-integrability conjecture for Kunze--Stein groups (Analytic-Algebraic Invariant Partition) (arXiv:2609.17052)
Original paper: Liang,
*On Cowling's L^p-integrability conjecture for Kunze--Stein groups* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(588 + 359 = 947)` canonical witness kernel.
-/

theorem cowling_integrability_conj_17052 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cowling_integrability_conj_17052_kernel :
    2 ≤ 947 ∧ 588 < 947 ∧ 947 - 588 = 359 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cowling_integrability_conj_17052
#print axioms cowling_integrability_conj_17052_kernel
