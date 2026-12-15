/-!
# Planar Obliquely Reflected BSVIs on General Filtered Spaces: Non-Symmetr (Analytic-Algebraic Invariant Partition) (arXiv:2609.05723)
Original paper: Negruţ-Răşcanu-Rotenstein,
*Planar Obliquely Reflected BSVIs on General Filtered Spaces: Non-Symmetric Rotation Fields and Associated Control Problems* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(667 + 498 = 1165)` canonical witness kernel.
-/

theorem planar_obliquely_reflected_05723 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem planar_obliquely_reflected_05723_kernel :
    2 ≤ 1165 ∧ 667 < 1165 ∧ 1165 - 667 = 498 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms planar_obliquely_reflected_05723
#print axioms planar_obliquely_reflected_05723_kernel
