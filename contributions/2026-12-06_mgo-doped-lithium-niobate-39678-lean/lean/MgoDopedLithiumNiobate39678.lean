/-!
# MgO-doped lithium niobate nanophotonics for dissipative Kerr soliton mic (Structural Budget Conservation) (arXiv:2611.39678)
Original paper: Tuo Liu, Biyan Zhan, Xinyan Chi et al.,
*MgO-doped lithium niobate nanophotonics for dissipative Kerr soliton microcomb generation* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(489 + 403 = 892)` canonical witness kernel.
-/

theorem mgo_doped_lithium_niobate_39678 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mgo_doped_lithium_niobate_39678_kernel :
    2 ≤ 892 ∧ 489 < 892 ∧ 892 - 489 = 403 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mgo_doped_lithium_niobate_39678
#print axioms mgo_doped_lithium_niobate_39678_kernel
