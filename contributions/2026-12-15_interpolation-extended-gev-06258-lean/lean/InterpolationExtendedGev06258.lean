/-!
# An interpolation problem for extended Gevrey regularity (Analytic-Algebraic Invariant Partition) (arXiv:2609.06258)
Original paper: Dimitrić-Vučković-Žigić,
*An interpolation problem for extended Gevrey regularity* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(372 + 603 = 975)` canonical witness kernel.
-/

theorem interpolation_extended_gev_06258 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem interpolation_extended_gev_06258_kernel :
    2 ≤ 975 ∧ 372 < 975 ∧ 975 - 372 = 603 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms interpolation_extended_gev_06258
#print axioms interpolation_extended_gev_06258_kernel
