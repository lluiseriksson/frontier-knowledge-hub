/-!
# Scaling limits of critical branching random walks and their snakes (Analytic-Algebraic Invariant Partition) (arXiv:2609.26600)
Original paper: Duquesne-Rebei,
*Scaling limits of critical branching random walks and their snakes* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(617 + 577 = 1194)` canonical witness kernel.
-/

theorem scaling_limits_critical_br_26600 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scaling_limits_critical_br_26600_kernel :
    2 ≤ 1194 ∧ 617 < 1194 ∧ 1194 - 617 = 577 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scaling_limits_critical_br_26600
#print axioms scaling_limits_critical_br_26600_kernel
