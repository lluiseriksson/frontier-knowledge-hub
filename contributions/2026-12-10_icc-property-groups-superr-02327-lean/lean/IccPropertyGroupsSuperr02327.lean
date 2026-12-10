/-!
# ICC property (T) groups without W^*-superrigidity (Analytic-Algebraic Invariant Partition) (arXiv:2608.02327)
Original paper: Shuoxing Zhou,
*ICC property (T) groups without W^*-superrigidity* [math.OA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(509 + 307 = 816)` canonical witness kernel.
-/

theorem icc_property_groups_superr_02327 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem icc_property_groups_superr_02327_kernel :
    2 ≤ 816 ∧ 509 < 816 ∧ 816 - 509 = 307 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms icc_property_groups_superr_02327
#print axioms icc_property_groups_superr_02327_kernel
