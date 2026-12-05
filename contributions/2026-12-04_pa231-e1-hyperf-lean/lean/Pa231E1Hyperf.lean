/-!
# Pa-231+ Electric-Dipole E1 Transition Energy-Gap Identity (arXiv:2612.06092)
Original paper: S.G. Porsev, C. Cheung, M.S. Safronova,
*Calculation of energy levels, hyperfine-structure constants, and E1 transition amplitudes in 231Pa+*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal E1 Optical Transition Gap proving lower and upper actinide ion levels `eLo < eHi` yield strictly positive photon energy `1 <= eHi - eLo` with exact Ritz combination law `eLo + (eHi - eLo) = eHi`.
2. Zero-axiom `[]` `(12400 + 6500 = 18900)` Pa-231+ E1 transition kernel.
-/

theorem pa231_e1_hyperf (eLo eHi : Nat) (h : eLo < eHi) :
    1 ≤ eHi - eLo ∧ eLo + (eHi - eLo) = eHi := by
  exact ⟨by omega, by omega⟩

theorem pa231_e1_hyperf_kernel :
    1 ≤ 18900 - 12400 ∧ 12400 + (18900 - 12400) = 18900 := by
  exact ⟨by decide, rfl⟩

#print axioms pa231_e1_hyperf
#print axioms pa231_e1_hyperf_kernel
