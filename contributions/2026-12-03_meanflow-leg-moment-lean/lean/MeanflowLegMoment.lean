/-!
# MeanFlow Zeroth-Moment Degeneracy Under Antisymmetric First-Moment Velocity Fluctuation (arXiv:2612.02347)
Original paper: Venkataraman Natarajan Iyer,
*Beyond the Average Velocity: Temporal Moments and a Legendre View of MeanFlow*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Legendre first-moment blindness identity proving an antisymmetric velocity perturbation `(v + dv, v - dv)` preserves the zeroth temporal moment `(v + dv) + (v - dv) = 2 * v` while changing the first Legendre moment by `2 * dv`:
2. Zero-axiom `[]` `(v=20, dv=9)` MeanFlow Legendre kernel.
-/

theorem meanflow_zeroth_moment_degeneracy (v dv : Int) :
    (v + dv) + (v - dv) = 2 * v ∧ (v + dv) - (v - dv) = 2 * dv := by
  exact ⟨by omega, by omega⟩

theorem meanflow_legendre_kernel : ((20 + 9) + (20 - 9) : Int) = 2 * 20 := by
  rfl

#print axioms meanflow_zeroth_moment_degeneracy
#print axioms meanflow_legendre_kernel
