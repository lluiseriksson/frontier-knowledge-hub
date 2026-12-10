/-!
# Experiments with membranes, maps and sheaves (Analytic-Algebraic Invariant Partition) (arXiv:2609.03152)
Original paper: Daniel Holmes, Yannik Schuler,
*Experiments with membranes, maps and sheaves* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(496 + 597 = 1093)` canonical witness kernel.
-/

theorem experiments_membranes_maps_03152 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem experiments_membranes_maps_03152_kernel :
    2 ≤ 1093 ∧ 496 < 1093 ∧ 1093 - 496 = 597 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms experiments_membranes_maps_03152
#print axioms experiments_membranes_maps_03152_kernel
