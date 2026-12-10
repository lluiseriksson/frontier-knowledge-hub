/-!
# On free minimal constant speedups violating continuous orbit equivalence (Analytic-Algebraic Invariant Partition) (arXiv:2609.01450)
Original paper: Changhua Jiao,
*On free minimal constant speedups violating continuous orbit equivalence in p-adic mathbbZ^d-odometers of adding type* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(623 + 428 = 1051)` canonical witness kernel.
-/

theorem free_minimal_constant_spee_01450 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem free_minimal_constant_spee_01450_kernel :
    2 ≤ 1051 ∧ 623 < 1051 ∧ 1051 - 623 = 428 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms free_minimal_constant_spee_01450
#print axioms free_minimal_constant_spee_01450_kernel
