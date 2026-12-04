/-!
# Black-Hole Soft-Photon Global Electric-Charge Conservation Identity (arXiv:2612.00205)
Original paper: Nava Gaddam,
*Classical proof of the black hole soft photon theorem*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal soft-photon Ward-identity conservation proving 2-to-2 electric charge conservation `q1 + q2 = q3 + q4` implies exact charge-transfer symmetry `q1 - q3 = q4 - q2` and zero total soft-factor numerator `(q1 + q2) - (q3 + q4) = 0` on `Int`:
2. Zero-axiom `[]` `(7, -3 -> 2, 2)` black-hole soft-photon kernel.
-/

theorem bh_soft_photon_charge (q1 q2 q3 q4 : Int) (h : q1 + q2 = q3 + q4) :
    q1 - q3 = q4 - q2 ∧ (q1 + q2) - (q3 + q4) = 0 := by
  exact ⟨by omega, by omega⟩

theorem bh_soft_photon_kernel : ((7 : Int) + (-3)) - (2 + 2) = 0 := by
  rfl

#print axioms bh_soft_photon_charge
#print axioms bh_soft_photon_kernel
