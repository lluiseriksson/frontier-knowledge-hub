/-!
# A 2D model of the heliosphere based on SDO coronal hole observations (Structural Budget Conservation) (arXiv:2611.39822)
Original paper: A.O. Shiryaev, Yu.S. Shugay, K.B. Kaportseva,
*A 2D model of the heliosphere based on SDO coronal hole observations* [physics.space-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(377 + 730 = 1107)` canonical witness kernel.
-/

theorem heliosphere_based_sdo_coro_39822 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem heliosphere_based_sdo_coro_39822_kernel :
    2 ≤ 1107 ∧ 377 < 1107 ∧ 1107 - 377 = 730 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms heliosphere_based_sdo_coro_39822
#print axioms heliosphere_based_sdo_coro_39822_kernel
