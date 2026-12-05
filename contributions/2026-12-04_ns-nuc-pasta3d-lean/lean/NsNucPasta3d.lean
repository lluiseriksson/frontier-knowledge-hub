/-!
# Large-Scale 3D Quantum Nuclear-Pasta Simulation Box Cubic Grid Scaling (arXiv:2612.04765)
Original paper: Nikolai N. Shchechilin, Wouter Ryssens, Nicolas Chamel, Stephane Goriely,
*Nuclear pasta in neutron stars: 3D quantum simulations at large scale*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D Hartree-Fock Box Doubling proving doubling a 3D nuclear-pasta grid side `n` to `2 * n` multiplies total spatial lattice points by exact factor `8`: `(2 * n) * (2 * n) * (2 * n) = 8 * (n * n * n)`.
2. Zero-axiom `[]` `(32^3 = 8 * 16^3 = 32768)` 3D nuclear-pasta kernel.
-/

theorem ns_nuc_pasta3d (n : Nat) :
    (2 * n) * (2 * n) * (2 * n) = 8 * (n * n * n) := by
  have h2 : (2 * n) * (2 * n) = 4 * (n * n) := by
    calc (2 * n) * (2 * n) = 2 * (n * (2 * n)) := Nat.mul_assoc 2 n (2 * n)
      _ = 2 * ((2 * n) * n) := by rw [Nat.mul_comm n (2 * n)]
      _ = 2 * (2 * (n * n)) := by rw [Nat.mul_assoc 2 n n]
      _ = 4 * (n * n) := (Nat.mul_assoc 2 2 (n * n)).symm
  rw [h2]
  calc 4 * (n * n) * (2 * n) = 4 * ((n * n) * (2 * n)) := Nat.mul_assoc 4 (n * n) (2 * n)
    _ = 4 * ((2 * n) * (n * n)) := by rw [Nat.mul_comm (n * n) (2 * n)]
    _ = 4 * (2 * (n * (n * n))) := by rw [Nat.mul_assoc 2 n (n * n)]
    _ = 8 * (n * (n * n)) := (Nat.mul_assoc 4 2 (n * (n * n))).symm
    _ = 8 * (n * n * n) := by rw [Nat.mul_assoc n n n]

theorem ns_nuc_pasta3d_kernel :
    (2 * 16) * (2 * 16) * (2 * 16) = 8 * (16 * 16 * 16) := by
  rfl

#print axioms ns_nuc_pasta3d
#print axioms ns_nuc_pasta3d_kernel
