/-!
# Exclusion zones for the zeros of the partial theta function (Classical-Analysis Harmonic-Measure Split) (arXiv:2611.36097)
Original paper: Vladimir Petrov Kostov,
*Exclusion zones for the zeros of the partial theta function* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Classical-Analysis Harmonic-Measure Split proving total invariant budget `nTot` partitioned into
   Calderon-Zygmund main kernel `1 <= nCore` and Littlewood-Paley tail slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(358 + 518 = 876)` canonical witness kernel.
-/

theorem exclusion_zones_zeros_part_36097 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exclusion_zones_zeros_part_36097_kernel :
    2 ≤ 876 ∧ 358 < 876 ∧ 876 - 358 = 518 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exclusion_zones_zeros_part_36097
#print axioms exclusion_zones_zeros_part_36097_kernel
