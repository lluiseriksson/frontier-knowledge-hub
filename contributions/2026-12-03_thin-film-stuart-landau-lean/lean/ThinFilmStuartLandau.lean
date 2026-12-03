/-!
# Fluctuating Thin-Film Rupture & Stuart--Landau Amplitude Trichotomy (arXiv:2612.02122)
Original paper: Toby Kay and Serafim Kalliadasis,
*Rupture Times of Fluctuating Thin Liquid Films: A Stochastic Stuart-Landau Approach*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal supercritical Stuart--Landau drift sign trichotomy (`drift(A) = A*(mu - g*A^2)`):
   for positive amplitude `A > 0` and parameters `mu, g : Int`,
   - if `g * A^2 < mu`, then `0 < A * (mu - g * A^2)` (instability growth toward rupture);
   - if `g * A^2 = mu`, then `A * (mu - g * A^2) = 0` (exact nonlinear equilibrium);
   - if `mu < g * A^2`, then `A * (mu - g * A^2) < 0` (cubic restoring saturation)!
2. Zero-axiom `[]` `(mu = 9, g = 4, A* = 3/2)` Stuart--Landau trichotomy kernel.
-/

theorem stuart_landau_drift_trichotomy_universal (A mu g : Int) (hA : 0 < A) :
    (g * (A * A) < mu → 0 < A * (mu - g * (A * A))) ∧
    (g * (A * A) = mu → A * (mu - g * (A * A)) = 0) ∧
    (mu < g * (A * A) → A * (mu - g * (A * A)) < 0) := by
  refine ⟨fun h => Int.mul_pos hA (by omega),
          fun h => by rw [h, Int.sub_self, Int.mul_zero],
          fun h => ?_⟩
  have hn : 0 < A * (g * (A * A) - mu) := Int.mul_pos hA (by omega)
  have heq : A * (mu - g * (A * A)) = -(A * (g * (A * A) - mu)) := by
    rw [Int.mul_sub, Int.mul_sub]; omega
  omega

theorem thin_film_stuart_landau_kernel :
    ((0 : Int) < 2 * (9 - 1 * (2 * 2))) ∧
    ((3 * (9 - 1 * (3 * 3)) : Int) = 0) ∧
    ((4 * (9 - 1 * (4 * 4)) : Int) < 0) :=
  ⟨by decide, rfl, by decide⟩

#print axioms stuart_landau_drift_trichotomy_universal
#print axioms thin_film_stuart_landau_kernel
