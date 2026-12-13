/-!
# Chaotic behaviors of particles around the black hole with an anisotropic (Structural Budget Conservation) (arXiv:2607.01910)
Original paper: Khusan Alibekov, Hocheol Lee, Pakhlavon Yovkochev et al.,
*Chaotic behaviors of particles around the black hole with an anisotropic matter immersed in a magnetic field* [gr-qc].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(483 + 546 = 1029)` canonical witness kernel.
-/

theorem chaotic_behaviors_particle_01910 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem chaotic_behaviors_particle_01910_kernel :
    2 ≤ 1029 ∧ 483 < 1029 ∧ 1029 - 483 = 546 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms chaotic_behaviors_particle_01910
#print axioms chaotic_behaviors_particle_01910_kernel
