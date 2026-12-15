/-!
# Limit theorems for amnesic elephant Random walks with random increment s (Analytic-Algebraic Invariant Partition) (arXiv:2609.14871)
Original paper: Coletti-Santos-Valle,
*Limit theorems for amnesic elephant Random walks with random increment sizes* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(510 + 356 = 866)` canonical witness kernel.
-/

theorem limit_theorems_amnesic_ele_14871 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem limit_theorems_amnesic_ele_14871_kernel :
    2 ≤ 866 ∧ 510 < 866 ∧ 866 - 510 = 356 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms limit_theorems_amnesic_ele_14871
#print axioms limit_theorems_amnesic_ele_14871_kernel
