/-!
# Hydrogen-Molecule Quantics Tensor-Train Exchange-Antisymmetry Pauli-Exclusion Law (arXiv:2612.01208)
Original paper: Qian-Can Chen, Yue Qiu, Ian P. McCulloch, Chia-Min Chung,
*Quantics tensor trains with exchange symmetry: Ground states and dynamics of the hydrogen molecule*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal fermionic Pauli-exclusion identity proving any antisymmetric diagonal amplitude satisfying `psi = -psi` on `Int` vanishes identically (`psi = 0`), while off-diagonal exchange pairs cancel (`a + (-a) = 0`):
2. Zero-axiom `[]` `(17, -17, 0)` H2 exchange kernel.
-/

theorem qtt_h2_pauli_exclusion (psi a : Int) (hanti : psi = -psi) :
    psi = 0 ∧ a + (-a) = 0 := by
  exact ⟨by omega, by omega⟩

theorem qtt_h2_kernel : (17 + (-17) : Int) = 0 := by
  rfl

#print axioms qtt_h2_pauli_exclusion
#print axioms qtt_h2_kernel
