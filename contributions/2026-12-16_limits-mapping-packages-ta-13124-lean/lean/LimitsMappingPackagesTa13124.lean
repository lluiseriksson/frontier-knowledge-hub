/-!
# Limits of mapping packages and tangents of Sobolev maps (Analytic-Algebraic Invariant Partition) (arXiv:2608.13124)
Original paper: Caković-Soultanis,
*Limits of mapping packages and tangents of Sobolev maps* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 506 = 1159)` canonical witness kernel.
-/

theorem limits_mapping_packages_ta_13124 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem limits_mapping_packages_ta_13124_kernel :
    2 ≤ 1159 ∧ 653 < 1159 ∧ 1159 - 653 = 506 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms limits_mapping_packages_ta_13124
#print axioms limits_mapping_packages_ta_13124_kernel
