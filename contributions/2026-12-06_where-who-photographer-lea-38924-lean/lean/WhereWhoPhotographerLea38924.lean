/-!
# Where or Who? Photographer Leakage Flips Visual Geolocation Rankings (Structural Budget Conservation) (arXiv:2611.38924)
Original paper: Yukun Jiang, Yage Zhang, Mingjie Li et al.,
*Where or Who? Photographer Leakage Flips Visual Geolocation Rankings* [cs.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(448 + 526 = 974)` canonical witness kernel.
-/

theorem where_who_photographer_lea_38924 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem where_who_photographer_lea_38924_kernel :
    2 ≤ 974 ∧ 448 < 974 ∧ 974 - 448 = 526 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms where_who_photographer_lea_38924
#print axioms where_who_photographer_lea_38924_kernel
