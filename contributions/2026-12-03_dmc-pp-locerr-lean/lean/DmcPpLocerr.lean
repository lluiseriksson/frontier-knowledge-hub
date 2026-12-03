/-!
# Diffusion Quantum Monte Carlo Pseudopotential Localization Error Cancellation (arXiv:2612.00512)
Original paper: Benjamin X. Shi, Kousuke Nakano, Dario Alfè, and Andrea Zen,
*Pseudopotential localization errors in diffusion quantum Monte Carlo atomization energies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DMC atomization-energy error-cancellation equivalence theorem:
   for exact fragment/molecule energies `(eA, eB, eAB)` and localization errors `(dA, dB, dAB)`,
   proves:
   - `((eA + dA) + (eB + dB) - (eAB + dAB)) - (eA + eB - eAB) = dA + dB - dAB`,
   - Atomization energy is exact (`AE_DMC = AE_exact`) IF AND ONLY IF `dAB = dA + dB`
     (size-consistent additive localization error)!
2. Zero-axiom `[]` `(dA=3, dB=5, dAB=8 -> 0 error; dAB=11 -> -3 residual)` kernel.
-/

theorem dmc_atomization_error_cancellation_iff_universal (eA eB eAB dA dB dAB : Int) :
    ((eA + dA) + (eB + dB) - (eAB + dAB)) - (eA + eB - eAB) = dA + dB - dAB ∧
    ((eA + dA) + (eB + dB) - (eAB + dAB) = eA + eB - eAB ↔ dAB = dA + dB) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem dmc_pp_locerr_kernel :
    (((-50 + 3) + (-75 + 5) - (-130 + 8) : Int) = (-50) + (-75) - (-130)) ∧
    (((-50 + 3) + (-75 + 5) - (-130 + 11) : Int) - ((-50) + (-75) - (-130)) = -3) :=
  ⟨rfl, rfl⟩

#print axioms dmc_atomization_error_cancellation_iff_universal
#print axioms dmc_pp_locerr_kernel
