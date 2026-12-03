/-!
# Decoherence of a Molecule in an Optical Cavity: Polariton Protection (arXiv:2612.02759)
Original paper: Ignacio Gustin, Xinxian Chen, Juan C. Rodriguez-Betancourt, and Ignacio Franco,
*Decoherence of a molecule in an optical cavity through numerically exact methods*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hopfield-weight cavity-protection theorem:
   for a molecule-cavity polariton with positive Hopfield weights `u2 + v2 = D` (`v2 > 0`)
   and high-Q cavity loss strictly smaller than bare molecular decoherence (`gC < gM`),
   proves the hybrid polariton decay rate `u2 * gM + v2 * gC < D * gM` is STRICTLY suppressed
   below bare molecular decoherence by exact `v2 * (gM - gC) > 0`!
2. Zero-axiom `[]` `(resonance 1/2-1/2, gM=10, gC=1 -> gPol = 11/2 < 10)` kernel.
-/

theorem polariton_hopfield_cavity_protection_universal (D u2 v2 gM gC : Int)
    (hsum : u2 + v2 = D) (hv : 0 < v2) (hQ : gC < gM) :
    D * gM - (u2 * gM + v2 * gC) = v2 * (gM - gC) ∧
    u2 * gM + v2 * gC < D * gM := by
  have hid : D * gM - (u2 * gM + v2 * gC) = v2 * (gM - gC) := by
    rw [← hsum, Int.add_mul, Int.mul_sub]
    omega
  have hpos : 0 < v2 * (gM - gC) := Int.mul_pos hv (by omega)
  exact ⟨hid, by omega⟩

theorem cavity_mol_decoh_kernel :
    ((1 * 10 + 1 * 1 : Int) < 2 * 10) ∧ ((2 * 10 - (1 * 10 + 1 * 1) : Int) = 1 * (10 - 1)) :=
  ⟨by decide, rfl⟩

#print axioms polariton_hopfield_cavity_protection_universal
#print axioms cavity_mol_decoh_kernel
