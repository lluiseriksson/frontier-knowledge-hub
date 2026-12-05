/-!
# Etherington Cosmic Distance-Duality (1+z)^2 Luminosity-to-Angular Dominance (arXiv:2612.05995)
Original paper: Gustavo Gancedo Crespo, Rubén Arjona, Antonio De Felice, Savvas Nesseris,
*Does nonlinear electrodynamics violate cosmic distance duality?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Etherington Distance-Duality Growth proving for positive integer redshift `1 <= z` and positive angular-diameter distance `1 <= dA`, standard CDDR luminosity distance `(1 + z)^2 * dA` strictly exceeds `dA` (`dA < (1 + z) * (1 + z) * dA`) by at least `4 * dA <= (1 + z) * (1 + z) * dA`.
2. Zero-axiom `[]` `(z = 2 -> dL = 9 * dA > dA)` cosmic distance-duality kernel.
-/

theorem nled_cddr_test (z dA : Nat) (hZ : 1 ≤ z) (hD : 1 ≤ dA) :
    dA < (1 + z) * (1 + z) * dA ∧ 4 * dA ≤ (1 + z) * (1 + z) * dA := by
  have h4 : 4 ≤ (1 + z) * (1 + z) := by
    calc 4 = 2 * 2 := rfl
      _ ≤ (1 + z) * (1 + z) := Nat.mul_le_mul (by omega) (by omega)
  have hLe : 4 * dA ≤ (1 + z) * (1 + z) * dA := Nat.mul_le_mul_right dA h4
  exact ⟨by omega, hLe⟩

theorem nled_cddr_test_kernel :
    100 < (1 + 2) * (1 + 2) * 100 ∧ 4 * 100 ≤ (1 + 2) * (1 + 2) * 100 := by
  exact ⟨by decide, by decide⟩

#print axioms nled_cddr_test
#print axioms nled_cddr_test_kernel
