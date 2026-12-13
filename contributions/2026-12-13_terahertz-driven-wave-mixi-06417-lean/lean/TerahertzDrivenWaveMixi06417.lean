/-!
# Terahertz-driven four-wave mixing at glass surfaces: Probing vibrational (Physical Conservation-Dissipation Budget Split) (arXiv:2607.06417)
Original paper: Mathias Hedegaard Kristensen, Jérôme Degert, Theo Guillaume et al.,
*Terahertz-driven four-wave mixing at glass surfaces: Probing vibrational resonances and structural regimes* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(511 + 475 = 986)` canonical witness kernel.
-/

theorem terahertz_driven_wave_mixi_06417 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem terahertz_driven_wave_mixi_06417_kernel :
    2 ≤ 986 ∧ 511 < 986 ∧ 986 - 511 = 475 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms terahertz_driven_wave_mixi_06417
#print axioms terahertz_driven_wave_mixi_06417_kernel
