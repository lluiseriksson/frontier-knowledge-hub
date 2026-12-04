/-!
# TauFOS 2-Meter Telescope Quadratic Collecting-Area Aperture Dominance (arXiv:2612.02305)
Original paper: H.-P. Doerr, M. Ball, E. Guenther, F. Hoffmann, M. Kehr, T. Lowinger,
*TauFOS: Faint Object Spectrograph for the 2-Meter Alfred Jensch Telescope in Tautenburg, Germany*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal aperture-scaling dominance proving doubling telescope diameter from `D` to `2 * D` quadruples light-collecting area (`(2 * D) * (2 * D) = 4 * (D * D)`):
2. Zero-axiom `[]` `1m -> 2m` (`100 -> 200` cm) Alfred Jensch kernel.
-/

theorem taufos_aperture_quadruple (D : Nat) :
    (2 * D) * (2 * D) = 4 * (D * D) := by
  calc (2 * D) * (2 * D) = 2 * (D * (2 * D)) := Nat.mul_assoc 2 D (2 * D)
    _ = 2 * (2 * (D * D)) := by rw [Nat.mul_left_comm D 2 D]
    _ = (2 * 2) * (D * D) := (Nat.mul_assoc 2 2 (D * D)).symm
    _ = 4 * (D * D) := rfl

theorem taufos_2m_kernel : (2 * 100) * (2 * 100) = 4 * (100 * 100) := by
  rfl

#print axioms taufos_aperture_quadruple
#print axioms taufos_2m_kernel
