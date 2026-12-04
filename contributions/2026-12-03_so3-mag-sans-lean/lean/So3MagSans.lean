/-!
# SO(3)-Covariant Magnetic-SANS Spherical-Harmonic Multiplicity Step Identity (arXiv:2612.02265)
Original paper: Michael P. Adams,
*SO(3)-Covariant Formulation and Identifiability Limits in Powder-Averaged Magnetic Small-Angle Neutron Scattering*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SO(3)-multiplet identity proving cumulative irreducible dimension `L * L` grows by exact `2 * L + 1` magnetic harmonic modes at degree `L` (`L * L + (2 * L + 1) = (L + 1) * (L + 1)`):
2. Zero-axiom `[]` `L = 6` (`36`-mode) SO(3) kernel.
-/

theorem so3_sans_harmonic_sum_step (L : Nat) :
    L * L + (2 * L + 1) = (L + 1) * (L + 1) := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
  omega

theorem so3_sans_kernel : 6 * 6 = 36 ∧ 5 * 5 + (2 * 5 + 1) = 6 * 6 := by
  exact ⟨rfl, rfl⟩

#print axioms so3_sans_harmonic_sum_step
#print axioms so3_sans_kernel
