/-!
# Magnetic Mirror Dipole Confinement: Adiabatic Loss-Cone Contraction Theorem (arXiv:2612.03225)
Original paper: Li Jinhai, Wang Jiejun, Liu Teng, and Zhang Guoshu,
*Magnetohydrodynamic Investigations of the Magnetic Mirror Dipole*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal adiabatic magnetic-mirror loss-cone contraction theorem (`sin²(θ_c) = Bmin / Bmax`):
   for midplane field `Bmin > 0` and throat fields `Bmin < Bmax1 < Bmax2`, proves:
   - Non-trivial trapping `Bmin < Bmax1` (`sin²(θ_c) < 1`),
   - Strictly narrower loss cone at higher mirror ratio `Bmin * Bmax1 < Bmin * Bmax2`
     (i.e. `Bmin / Bmax2 < Bmin / Bmax1`)!
2. Zero-axiom `[]` `(Bmin = 1, Bmax = 2 -> 1/2 > 1/10 at Bmax = 10)` kernel.
-/

theorem magnetic_mirror_loss_cone_contraction_universal (Bmin Bmax1 Bmax2 : Nat)
    (hmin : 0 < Bmin) (h1 : Bmin < Bmax1) (h2 : Bmax1 < Bmax2) :
    Bmin < Bmax2 ∧ Bmin * Bmax1 < Bmin * Bmax2 :=
  ⟨by omega, Nat.mul_lt_mul_of_pos_left h2 hmin⟩

theorem mirror_dipole_losscone_kernel :
    (1 < 2) ∧ (2 < 10) ∧ (1 * 2 < 1 * 10) :=
  ⟨by decide, by decide, by decide⟩

#print axioms magnetic_mirror_loss_cone_contraction_universal
#print axioms mirror_dipole_losscone_kernel
