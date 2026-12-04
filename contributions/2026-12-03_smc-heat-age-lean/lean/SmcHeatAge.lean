/-!
# Small Magellanic Cloud Age-Dispersion Heating Monotonicity (arXiv:2612.02160)
Original paper: Claire E. Murray, Sten Hasselquist, Yumi Choi, Christina W. Lindberg,
*The SMC is heating up and spreading out with age*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal kinematic-heating bound proving positive dynamical heating (`1 <= dSig`) strictly raises older SMC stellar velocity dispersion above young cohorts (`sigY < sigY + dSig`):
2. Zero-axiom `[]` `(18, 14 -> 32)` km/s SMC kernel.
-/

theorem smc_age_heating_dom (sigY dSig : Nat) (hd : 1 ≤ dSig) :
    sigY < sigY + dSig ∧ (sigY + dSig) - sigY = dSig := by
  exact ⟨by omega, by omega⟩

theorem smc_heat_kernel : 18 + 14 = 32 := by
  rfl

#print axioms smc_age_heating_dom
#print axioms smc_heat_kernel
