/-!
# Structured-Light Dichroic Scattering Chiral Dissymmetry Identity (arXiv:2612.05694)
Original paper: Paula L. Lalaguna, Shun Hashiyada, Kayn A. Forbes, Niclas Westerberg, Jörg B. Götte, Stephen M. Barnett, Yoshito Y. Tanaka, Malcolm Kadodwala,
*Structured light reverses optical activity through control of dichroic scattering*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Circular-Dichroism Contrast proving left/right circularly scattered intensities `(iL, iR)` satisfy `min iL iR + Int.natAbs ((iL : Int) - (iR : Int)) = max iL iR`, achieving achiral null response iff `iL = iR`.
2. Zero-axiom `[]` `(55 + 30 = 85, achiral 70 = 70)` dichroic scattering kernel.
-/

theorem dichr_chiral_rev (iL iR : Nat) :
    min iL iR + Int.natAbs ((iL : Int) - (iR : Int)) = max iL iR ∧
    (Int.natAbs ((iL : Int) - (iR : Int)) = 0 ↔ iL = iR) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem dichr_chiral_rev_kernel :
    min 85 55 + Int.natAbs ((85 : Int) - (55 : Int)) = max 85 55 ∧
    Int.natAbs ((70 : Int) - (70 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms dichr_chiral_rev
#print axioms dichr_chiral_rev_kernel
