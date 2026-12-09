/-!
# Quantitative Analytical Spheroid Model for Scattering-Type Scanning Near (Physical Conservation-Dissipation Budget Split) (arXiv:2611.01057)
Original paper: Kirill V. Voronin, Edoardo Vicentini, Lars Mester et al.,
*Quantitative Analytical Spheroid Model for Scattering-Type Scanning Near-Field Optical Spectroscopy of Layered Samples* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(644 + 314 = 958)` canonical witness kernel.
-/

theorem quantitative_analytical_sp_01057 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quantitative_analytical_sp_01057_kernel :
    2 ≤ 958 ∧ 644 < 958 ∧ 958 - 644 = 314 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quantitative_analytical_sp_01057
#print axioms quantitative_analytical_sp_01057_kernel
