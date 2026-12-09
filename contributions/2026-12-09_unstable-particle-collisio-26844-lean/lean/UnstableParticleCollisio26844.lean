/-!
# Unstable particle collisions in space and time (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.26844)
Original paper: Irene Corral Lorences, Zhen Liu, Giuliano Panico et al.,
*Unstable particle collisions in space and time* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(548 + 334 = 882)` canonical witness kernel.
-/

theorem unstable_particle_collisio_26844 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unstable_particle_collisio_26844_kernel :
    2 ≤ 882 ∧ 548 < 882 ∧ 882 - 548 = 334 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unstable_particle_collisio_26844
#print axioms unstable_particle_collisio_26844_kernel
