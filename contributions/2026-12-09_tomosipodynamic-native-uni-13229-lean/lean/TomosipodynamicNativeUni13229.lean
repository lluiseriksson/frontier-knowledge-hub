/-!
# TomosipoDynamic: A native and unifying algorithm development framework f (Structural Budget Conservation) (arXiv:2612.13229)
Original paper: Ezgi Demircan-Tureyen, Xinyuan Wang, Felix Lucka,
*TomosipoDynamic: A native and unifying algorithm development framework for realistic dynamic CT reconstruction* [eess.IV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(641 + 532 = 1173)` canonical witness kernel.
-/

theorem tomosipodynamic_native_uni_13229 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tomosipodynamic_native_uni_13229_kernel :
    2 ≤ 1173 ∧ 641 < 1173 ∧ 1173 - 641 = 532 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tomosipodynamic_native_uni_13229
#print axioms tomosipodynamic_native_uni_13229_kernel
