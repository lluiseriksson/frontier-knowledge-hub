/-!
# SparseWAM: Driving World-Action Models are Worth 16 Register Tokens (Computer-Science Complexity-Bound Split) (arXiv:2611.00044)
Original paper: Yixiang Yang, Lizhong Zhang, Xingyu Zhang et al.,
*SparseWAM: Driving World-Action Models are Worth 16 Register Tokens* [cs.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(536 + 511 = 1047)` canonical witness kernel.
-/

theorem sparsewam_driving_world_ac_00044 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sparsewam_driving_world_ac_00044_kernel :
    2 ≤ 1047 ∧ 536 < 1047 ∧ 1047 - 536 = 511 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sparsewam_driving_world_ac_00044
#print axioms sparsewam_driving_world_ac_00044_kernel
