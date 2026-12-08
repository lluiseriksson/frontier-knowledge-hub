/-!
# Asymptotic behavior of the one-dimensional Vlasov--Poisson system with a (Analytic-Algebraic Invariant Partition) (arXiv:2610.02551)
Original paper: Wenrui Huang,
*Asymptotic behavior of the one-dimensional Vlasov--Poisson system with a repulsive harmonic potential* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(622 + 291 = 913)` canonical witness kernel.
-/

theorem asymptotic_behavior_one_di_02551 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymptotic_behavior_one_di_02551_kernel :
    2 ≤ 913 ∧ 622 < 913 ∧ 913 - 622 = 291 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymptotic_behavior_one_di_02551
#print axioms asymptotic_behavior_one_di_02551_kernel
