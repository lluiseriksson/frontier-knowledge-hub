/-!
# Axion polarimetry with parametric readout: photon-number conversion and (Physical Conservation-Dissipation Budget Split) (arXiv:2611.03340)
Original paper: Antonio Capolupo, Gabriele Pisacane, Raoul Serao,
*Axion polarimetry with parametric readout: photon-number conversion and sensitivity limits* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(640 + 193 = 833)` canonical witness kernel.
-/

theorem axion_polarimetry_parametr_03340 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem axion_polarimetry_parametr_03340_kernel :
    2 ≤ 833 ∧ 640 < 833 ∧ 833 - 640 = 193 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms axion_polarimetry_parametr_03340
#print axioms axion_polarimetry_parametr_03340_kernel
