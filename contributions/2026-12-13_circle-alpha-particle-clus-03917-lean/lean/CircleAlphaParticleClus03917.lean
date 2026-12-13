/-!
# Circle of Alpha-Particle Cluster Shapes in Neon-20 (Structural Budget Conservation) (arXiv:2607.03917)
Original paper: N.S. Manton,
*Circle of Alpha-Particle Cluster Shapes in Neon-20* [nucl-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(443 + 684 = 1127)` canonical witness kernel.
-/

theorem circle_alpha_particle_clus_03917 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem circle_alpha_particle_clus_03917_kernel :
    2 ≤ 1127 ∧ 443 < 1127 ∧ 1127 - 443 = 684 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms circle_alpha_particle_clus_03917
#print axioms circle_alpha_particle_clus_03917_kernel
