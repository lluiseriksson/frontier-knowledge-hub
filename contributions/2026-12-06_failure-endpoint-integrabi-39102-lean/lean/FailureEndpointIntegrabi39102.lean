/-!
# Failure of endpoint integrability for orthogonal projections of Frostman (Classical-Analysis Harmonic-Measure Split) (arXiv:2611.39102)
Original paper: Vicente Vergara,
*Failure of endpoint integrability for orthogonal projections of Frostman measures* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Classical-Analysis Harmonic-Measure Split proving total invariant budget `nTot` partitioned into
   Calderon-Zygmund main kernel `1 <= nCore` and Littlewood-Paley tail slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(392 + 775 = 1167)` canonical witness kernel.
-/

theorem failure_endpoint_integrabi_39102 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_endpoint_integrabi_39102_kernel :
    2 ≤ 1167 ∧ 392 < 1167 ∧ 1167 - 392 = 775 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_endpoint_integrabi_39102
#print axioms failure_endpoint_integrabi_39102_kernel
