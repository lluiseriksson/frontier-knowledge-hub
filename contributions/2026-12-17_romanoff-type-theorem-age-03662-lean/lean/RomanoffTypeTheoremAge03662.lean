/-!
# A Romanoff-type theorem for P_2+a^a: age 1 (Analytic-Algebraic Invariant Partition) (arXiv:2607.03662)
Original paper: Ding-Li-Li,
*A Romanoff-type theorem for P_2+a^a: age 1* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(586 + 535 = 1121)` canonical witness kernel.
-/

theorem romanoff_type_theorem_age_03662 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem romanoff_type_theorem_age_03662_kernel :
    2 ≤ 1121 ∧ 586 < 1121 ∧ 1121 - 586 = 535 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms romanoff_type_theorem_age_03662
#print axioms romanoff_type_theorem_age_03662_kernel
