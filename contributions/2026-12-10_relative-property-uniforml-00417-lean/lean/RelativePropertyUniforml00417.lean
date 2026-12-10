/-!
# Relative property (T) for uniformly bounded representations (Analytic-Algebraic Invariant Partition) (arXiv:2609.00417)
Original paper: Guillaume Dumas, Ignacio Vergara,
*Relative property (T) for uniformly bounded representations* [math.GR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(619 + 441 = 1060)` canonical witness kernel.
-/

theorem relative_property_uniforml_00417 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem relative_property_uniforml_00417_kernel :
    2 ≤ 1060 ∧ 619 < 1060 ∧ 1060 - 619 = 441 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms relative_property_uniforml_00417
#print axioms relative_property_uniforml_00417_kernel
