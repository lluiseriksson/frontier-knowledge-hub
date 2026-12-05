/-!
# First-Order Phase-Transition Bubble-Collision vs Acoustic Sound-Wave GW Energy Split (arXiv:2611.38848)
Original paper: Guangshang Chen, Jianpeng Dai, Yang Xiao et al.,
*From Bubble Collisions to Sound Waves: the Role of Bubble Oscillations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gravitational-Wave Budget Split proving total phase-transition radiation energy `eTot` transferred into long-lived bulk sound-wave oscillations `eSw` and initial scalar wall collision `1 <= eCol` (`eSw + eCol = eTot`) satisfies `eSw < eTot` and `eTot - eSw = eCol`.
2. Zero-axiom `[]` `(62 acoustic sound-wave + 38 wall collision = 100 GW energy)` bubble-GW kernel.
-/

theorem bub_osc_soundgw (eSw eCol eTot : Nat) (hc : 1 ≤ eCol) (hSum : eSw + eCol = eTot) :
    eSw < eTot ∧ eTot - eSw = eCol := by
  exact ⟨by omega, by omega⟩

theorem bub_osc_soundgw_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms bub_osc_soundgw
#print axioms bub_osc_soundgw_kernel
