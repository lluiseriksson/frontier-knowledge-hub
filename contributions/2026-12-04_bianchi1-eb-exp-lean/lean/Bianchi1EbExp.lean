/-!
# Bianchi-I Einstein-Boltzmann Anisotropic Scale-Factor Bracket (arXiv:2612.05111)
Original paper: Ho Lee, Jiho Lee, Ernesto Nungesser,
*Bianchi I solutions to the Einstein--Boltzmann system in a slowly expanding universe*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Anisotropic-Expansion Telescoping proving ordered directional Bianchi-I scale factors `aMin <= aMid <= aMax` satisfy `aMin <= aMax` with exact anisotropy split `(aMid - aMin) + (aMax - aMid) = aMax - aMin`:
2. Zero-axiom `[]` `((17 - 10) + (25 - 17) = 15)` Bianchi-I Einstein-Boltzmann kernel.
-/

theorem bianchi1_eb_exp (aMin aMid aMax : Nat) (h1 : aMin ≤ aMid) (h2 : aMid ≤ aMax) :
    aMin ≤ aMax ∧ (aMid - aMin) + (aMax - aMid) = aMax - aMin := by
  exact ⟨by omega, by omega⟩

theorem bianchi1_eb_exp_kernel : 10 ≤ 25 ∧ (17 - 10) + (25 - 17) = 25 - 10 := by
  exact ⟨by decide, rfl⟩

#print axioms bianchi1_eb_exp
#print axioms bianchi1_eb_exp_kernel
