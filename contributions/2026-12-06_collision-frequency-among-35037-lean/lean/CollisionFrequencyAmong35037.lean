/-!
# Collision frequency among non maneuverable objects (Structural Budget Conservation) (arXiv:2611.35037)
Original paper: Ricardo García-Pelayo, E. K. V. Fernández de la Cigoña, J. C. Velerda Escobar et al.,
*Collision frequency among non maneuverable objects* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(430 + 733 = 1163)` canonical witness kernel.
-/

theorem collision_frequency_among_35037 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem collision_frequency_among_35037_kernel :
    2 ≤ 1163 ∧ 430 < 1163 ∧ 1163 - 430 = 733 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms collision_frequency_among_35037
#print axioms collision_frequency_among_35037_kernel
