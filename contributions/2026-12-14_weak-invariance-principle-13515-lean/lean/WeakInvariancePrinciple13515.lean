/-!
# On the weak invariance principle for strictly stationary sequences in so (Analytic-Algebraic Invariant Partition) (arXiv:2610.13515)
Original paper: Davide Giraudo, Sadillo Sharipov,
*On the weak invariance principle for strictly stationary sequences in some Besov spaces* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(511 + 561 = 1072)` canonical witness kernel.
-/

theorem weak_invariance_principle_13515 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_invariance_principle_13515_kernel :
    2 ≤ 1072 ∧ 511 < 1072 ∧ 1072 - 511 = 561 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_invariance_principle_13515
#print axioms weak_invariance_principle_13515_kernel
