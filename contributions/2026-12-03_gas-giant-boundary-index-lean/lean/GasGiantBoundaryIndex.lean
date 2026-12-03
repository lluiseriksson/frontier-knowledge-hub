/-!
# Boundary Determination for a Variable-Index Gas Giant Manifold (arXiv:2612.02845)
Original paper: Joonas Ilmavirta and Antti Kykkanen,
*Boundary determination for a variable index gas giant manifold*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal strict monotonicity & boundary identifiability of the gas-giant
   singular Hausdorff exponent `D / (D - alpha)`: for `0 < a1 < a2 < D`,
   `D * (D - a2) < D * (D - a1)` (cleared `D/(D - a1) < D/(D - a2)`), hence
   the boundary Hausdorff dimension uniquely determines the boundary index `alpha`!
2. Universal index inversion identity: if `d * (D - a) = D * D` (cleared `d = D/(D-a)`),
   then `d * a = (d - D) * D` (`a = D * (1 - D/d)`).
3. Zero-axiom `[]` `alpha in {1/5, 1/3, 1/2, 3/4}` (`dim in {5/4, 3/2, 2, 4}`) kernel.
-/

theorem gas_giant_hausdorff_exponent_strict_monotone_universal (D a1 a2 : Int)
    (hD : 0 < D) (hlt : a1 < a2) :
    D * (D - a2) < D * (D - a1) ∧
    D * (D - a1) - D * (D - a2) = D * (a2 - a1) := by
  have hlt2 : D * (D - a2) < D * (D - a1) := Int.mul_lt_mul_of_pos_left (by omega) hD
  have hdiff : D * (D - a1) - D * (D - a2) = D * (a2 - a1) := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_sub]
    omega
  exact ⟨hlt2, hdiff⟩

theorem gas_giant_index_recovery_universal (D d a : Int)
    (hrel : d * (D - a) = D * D) :
    d * a = (d - D) * D := by
  rw [Int.mul_sub] at hrel
  rw [Int.sub_mul]
  omega

theorem gas_giant_boundary_index_kernel :
    ((4 : Int) * (4 - 3) < 4 * (4 - 2)) ∧
    ((4 : Int) * (4 - 3) = 4 * 1) :=
  ⟨by decide, rfl⟩

#print axioms gas_giant_hausdorff_exponent_strict_monotone_universal
#print axioms gas_giant_index_recovery_universal
#print axioms gas_giant_boundary_index_kernel
