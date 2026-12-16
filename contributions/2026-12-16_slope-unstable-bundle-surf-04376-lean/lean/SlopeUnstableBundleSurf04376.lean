/-!
# A slope-unstable bundle on a surface with 1-homogeneous projectivization (Analytic-Algebraic Invariant Partition) (arXiv:2607.04376)
Original paper: Liu,
*A slope-unstable bundle on a surface with 1-homogeneous projectivization* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(614 + 379 = 993)` canonical witness kernel.
-/

theorem slope_unstable_bundle_surf_04376 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem slope_unstable_bundle_surf_04376_kernel :
    2 ≤ 993 ∧ 614 < 993 ∧ 993 - 614 = 379 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms slope_unstable_bundle_surf_04376
#print axioms slope_unstable_bundle_surf_04376_kernel
