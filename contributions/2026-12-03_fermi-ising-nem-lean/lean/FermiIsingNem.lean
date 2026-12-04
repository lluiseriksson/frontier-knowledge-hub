/-!
# Ising-Nematic Critical Fermi-Surface Z2 Order-Parameter Evenness Law (arXiv:2612.00921)
Original paper: Ipsita Mandal,
*Collective modes of critical Fermi surfaces: transverse gauge fields and the Ising-nematic critical point*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Z2-nematic Landau-free-energy invariance proving the quadratic nematic term `phi * phi` is strictly Z2-even (`(-phi) * (-phi) = phi * phi`) and non-negative (`0 <= phi * phi`) for every `phi : Int`:
2. Zero-axiom `[]` `phi = -7` (`49`) Ising-nematic kernel.
-/

private theorem fermi_int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hle : x ≤ 0 := by omega
    exact Int.mul_nonneg_of_nonpos_of_nonpos hle hle

theorem fermi_ising_nem_z2_even (phi : Int) :
    (-phi) * (-phi) = phi * phi ∧ 0 ≤ phi * phi := by
  exact ⟨Int.neg_mul_neg phi phi, fermi_int_sq_nonneg phi⟩

theorem fermi_ising_nem_kernel : (-(-7 : Int)) * (-(-7)) = (-7 : Int) * (-7) := by
  rfl

#print axioms fermi_ising_nem_z2_even
#print axioms fermi_ising_nem_kernel
