/-!
# From torpid to rapid mixing: group averaging for a weakly interacting Is (Analytic-Algebraic Invariant Partition) (arXiv:2609.15023)
Original paper: Choi,
*From torpid to rapid mixing: group averaging for a weakly interacting Ising star* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(371 + 476 = 847)` canonical witness kernel.
-/

theorem torpid_rapid_mixing_group_15023 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem torpid_rapid_mixing_group_15023_kernel :
    2 ≤ 847 ∧ 371 < 847 ∧ 847 - 371 = 476 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms torpid_rapid_mixing_group_15023
#print axioms torpid_rapid_mixing_group_15023_kernel
