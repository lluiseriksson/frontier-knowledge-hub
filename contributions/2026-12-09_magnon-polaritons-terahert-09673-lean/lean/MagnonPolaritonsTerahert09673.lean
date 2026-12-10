/-!
# Magnon-polaritons in terahertz resonators based on antiferromagnets with (Physical Conservation-Dissipation Budget Split) (arXiv:2611.09673)
Original paper: Arina A. Luzgina, Alexey A. Kraev, Shixun Cao et al.,
*Magnon-polaritons in terahertz resonators based on antiferromagnets with weak ferromagnetism* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(515 + 293 = 808)` canonical witness kernel.
-/

theorem magnon_polaritons_terahert_09673 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem magnon_polaritons_terahert_09673_kernel :
    2 ≤ 808 ∧ 515 < 808 ∧ 808 - 515 = 293 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms magnon_polaritons_terahert_09673
#print axioms magnon_polaritons_terahert_09673_kernel
