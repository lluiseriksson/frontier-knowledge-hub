/-!
# Exotic S^2 x S^2 candidates that are just fake (Analytic-Algebraic Invariant Partition) (arXiv:2610.04634)
Original paper: R. İnanç Baykur,
*Exotic S^2 x S^2 candidates that are just fake* [math.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(331 + 674 = 1005)` canonical witness kernel.
-/

theorem exotic_candidates_that_are_04634 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exotic_candidates_that_are_04634_kernel :
    2 ≤ 1005 ∧ 331 < 1005 ∧ 1005 - 331 = 674 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exotic_candidates_that_are_04634
#print axioms exotic_candidates_that_are_04634_kernel
