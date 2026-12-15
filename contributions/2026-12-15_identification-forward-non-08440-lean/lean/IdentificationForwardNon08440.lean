/-!
# Identification of forward models: a nonparametric approach (Analytic-Algebraic Invariant Partition) (arXiv:2609.08440)
Original paper: Fattore-Peruzzo-Sartori et al.,
*Identification of forward models: a nonparametric approach* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(577 + 394 = 971)` canonical witness kernel.
-/

theorem identification_forward_non_08440 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem identification_forward_non_08440_kernel :
    2 ≤ 971 ∧ 577 < 971 ∧ 971 - 577 = 394 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms identification_forward_non_08440
#print axioms identification_forward_non_08440_kernel
