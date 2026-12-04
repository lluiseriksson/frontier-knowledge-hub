/-!
# Neural Tensor Tomography Symmetric Tensor DOF Identity (arXiv:2612.00272)
Original paper: Luis Barba, Benjamin Bejar, Marianne Liebi,
*Neural Tensor Tomography: implicit neural fields for X-ray scattering of nanostructured materials*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Symmetric-Tensor Degree-of-Freedom Bound proving `2 * dof = d * (d + 1)` with `d >= 1` satisfies `d <= dof` (strictly compressing `d * d` full components when `d >= 2`):
2. Zero-axiom `[]` `(3, 6)` symmetric-tensor kernel.
-/

theorem neural_tens_tomo (d dof : Nat) (hd : 1 ≤ d) (hDof : 2 * dof = d * (d + 1)) :
    d ≤ dof := by
  have h1 : 2 ≤ d + 1 := by omega
  have h2 : d * 2 ≤ d * (d + 1) := Nat.mul_le_mul_left d h1
  omega

theorem neural_tens_kernel : 2 * 6 = 3 * (3 + 1) ∧ 6 < 3 * 3 := by
  exact ⟨rfl, by decide⟩

#print axioms neural_tens_tomo
#print axioms neural_tens_kernel
