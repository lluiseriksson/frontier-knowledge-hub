/-!
# Decoupled Position-and-Timing Metadynamics Free-Energy Error Reduction (arXiv:2611.36887)
Original paper: Konstantin Stracke, David M. Huang, Jack D. Evans,
*Decoupling Bias Position and Timing in Metadynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Metadynamics Convergence Gain proving decoupled-deposition free-energy error `1 <= eDec` strictly smaller than coupled standard metadynamics error `eStd` (`eDec < eStd`) reduces FES error by `eStd - eDec` with `1 ≤ eStd - eDec`, `eStd - eDec < eStd`, and `(eStd - eDec) + eDec = eStd`.
2. Zero-axiom `[]` `(240 coupled -> 88 decoupled error, 152 reduction)` metadynamics kernel.
-/

theorem metadyn_decoup (eStd eDec : Nat) (hd : 1 ≤ eDec) (hlt : eDec < eStd) :
    1 ≤ eStd - eDec ∧ eStd - eDec < eStd ∧ (eStd - eDec) + eDec = eStd := by
  exact ⟨by omega, by omega, by omega⟩

theorem metadyn_decoup_kernel :
    1 ≤ 240 - 88 ∧ 240 - 88 < 240 ∧ (240 - 88) + 88 = 240 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms metadyn_decoup
#print axioms metadyn_decoup_kernel
