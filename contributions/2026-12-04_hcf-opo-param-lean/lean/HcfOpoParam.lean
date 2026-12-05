/-!
# Hollow-Core Fibre OPO Photon-Energy Conservation Identity (arXiv:2612.05464)
Original paper: Abdelrahman Almeghari, Ian A. Davidson, Francesco Poletti, John C. Travers, Federico Belli,
*Hollow-Core Fibre Optical Parametric Oscillators*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Parametric Energy Conservation proving three-wave mixing pump frequency `wP = wS + wI` with positive signal and idler frequencies `1 <= wS, wI` strictly bounds both generated bands below the pump (`wS < wP ∧ wI < wP`) with exact recovery `wP - wS = wI`.
2. Zero-axiom `[]` `(190 + 90 = 280)` hollow-core OPO kernel.
-/

theorem hcf_opo_param (wP wS wI : Nat) (hE : wS + wI = wP) (hS : 1 ≤ wS) (hI : 1 ≤ wI) :
    wS < wP ∧ wI < wP ∧ wP - wS = wI := by
  exact ⟨by omega, by omega, by omega⟩

theorem hcf_opo_param_kernel :
    190 < 280 ∧ 90 < 280 ∧ 280 - 190 = 90 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hcf_opo_param
#print axioms hcf_opo_param_kernel
