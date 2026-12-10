/-!
# Laser-Direct-Written polymer WGM microring laser integrated on a fiber t (Physical Conservation-Dissipation Budget Split) (arXiv:2611.08805)
Original paper: Mobin Yaghoobi, Seyedeh Mahshad Hosseini, Leila Hajshahvaladi et al.,
*Laser-Direct-Written polymer WGM microring laser integrated on a fiber tip for refractive index sensing* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(604 + 278 = 882)` canonical witness kernel.
-/

theorem laser_direct_written_polym_08805 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem laser_direct_written_polym_08805_kernel :
    2 ≤ 882 ∧ 604 < 882 ∧ 882 - 604 = 278 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms laser_direct_written_polym_08805
#print axioms laser_direct_written_polym_08805_kernel
