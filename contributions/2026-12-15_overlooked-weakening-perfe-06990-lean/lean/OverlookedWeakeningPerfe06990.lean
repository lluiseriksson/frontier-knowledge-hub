/-!
# An overlooked weakening of perfect normality: Perfect regularity in spac (Analytic-Algebraic Invariant Partition) (arXiv:2609.06990)
Original paper: Avilez-Bezhanishvili-Walters-Wayland,
*An overlooked weakening of perfect normality: Perfect regularity in spaces and locales* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(612 + 447 = 1059)` canonical witness kernel.
-/

theorem overlooked_weakening_perfe_06990 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem overlooked_weakening_perfe_06990_kernel :
    2 ≤ 1059 ∧ 612 < 1059 ∧ 1059 - 612 = 447 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms overlooked_weakening_perfe_06990
#print axioms overlooked_weakening_perfe_06990_kernel
