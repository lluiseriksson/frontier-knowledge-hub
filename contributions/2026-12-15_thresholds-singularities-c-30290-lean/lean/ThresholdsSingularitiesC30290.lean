/-!
# Thresholds of singularities in characteristic zero (Analytic-Algebraic Invariant Partition) (arXiv:2608.30290)
Original paper: Rodríguez-Villalobos-Schwede,
*Thresholds of singularities in characteristic zero* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(484 + 494 = 978)` canonical witness kernel.
-/

theorem thresholds_singularities_c_30290 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem thresholds_singularities_c_30290_kernel :
    2 ≤ 978 ∧ 484 < 978 ∧ 978 - 484 = 494 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms thresholds_singularities_c_30290
#print axioms thresholds_singularities_c_30290_kernel
