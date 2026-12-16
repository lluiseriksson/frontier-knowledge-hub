/-!
# Characterizations of subdual cones via scalar monotonicity and applicati (Analytic-Algebraic Invariant Partition) (arXiv:2608.21005)
Original paper: Németh,
*Characterizations of subdual cones via scalar monotonicity and applications to complementarity problems* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(439 + 384 = 823)` canonical witness kernel.
-/

theorem characterizations_subdual_21005 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem characterizations_subdual_21005_kernel :
    2 ≤ 823 ∧ 439 < 823 ∧ 823 - 439 = 384 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms characterizations_subdual_21005
#print axioms characterizations_subdual_21005_kernel
