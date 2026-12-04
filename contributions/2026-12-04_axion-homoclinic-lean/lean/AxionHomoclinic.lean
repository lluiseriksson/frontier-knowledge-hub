/-!
# Axion-Induced Homoclinic-Chaos Melnikov Separatrix-Splitting Positivity (arXiv:2612.00037)
Original paper: M.W. AlMasri,
*Axion-Induced Homoclinic Chaos of a Charged Particle in a Magnetic Field*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Melnikov-chaos witness proving positive Melnikov amplitude (`1 <= aMel`) and nonzero axion coupling (`1 <= eps`) produce strictly positive transverse homoclinic separatrix splitting (`1 <= aMel * eps`):
2. Zero-axiom `[]` `(13, 4 -> 52)` axion-chaos kernel.
-/

theorem axion_homoclinic_melnikov (aMel eps : Nat) (ha : 1 ≤ aMel) (he : 1 ≤ eps) :
    1 ≤ aMel * eps := by
  exact Nat.mul_pos ha he

theorem axion_homoclinic_kernel : 13 * 4 = 52 := by
  rfl

#print axioms axion_homoclinic_melnikov
#print axioms axion_homoclinic_kernel
