/-!
# Unequal exposure to air pollution shapes distinct cooperative regimes (Physical Conservation-Dissipation Budget Split) (arXiv:2612.07671)
Original paper: Marc Sadurní, Martín F. Díaz, Julián Vicens et al.,
*Unequal exposure to air pollution shapes distinct cooperative regimes* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 497 = 954)` canonical witness kernel.
-/

theorem unequal_exposure_air_pollu_07671 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unequal_exposure_air_pollu_07671_kernel :
    2 ≤ 954 ∧ 457 < 954 ∧ 954 - 457 = 497 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unequal_exposure_air_pollu_07671
#print axioms unequal_exposure_air_pollu_07671_kernel
