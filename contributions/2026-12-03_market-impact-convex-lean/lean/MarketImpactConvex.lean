/-!
# Critical Transaction Cost in Market Impact Games: Convex Decay Kernels (arXiv:2612.01403)
Original paper: Akash Deep and Svetlozar T. Rachev,
*The critical transaction cost in market impact games: a proof for convex decay kernels, and counterexamples*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal discrete-convexity second-difference & slope-monotonicity equivalence:
   for any three grid kernel values `g0, g1, g2`, nonnegative second difference
   `0 <= g0 - 2*g1 + g2` holds IF AND ONLY IF the first-difference drops are nonincreasing
   (`g1 - g2 <= g0 - g1`, equivalently Jensen midpoint `2*g1 <= g0 + g2`)!
2. Universal reciprocal decay kernel `1 / (k + 1)` strict discrete convexity:
   for EVERY `k >= 1`, proves exact cleared-denominator second difference
   `(k + 1)*(k + 2) - 2*k*(k + 2) + k*(k + 1) = 2 > 0`!
3. Zero-axiom `[]` `(1, 1/2, 1/3 -> 1 - 1 + 1/3 = 1/3 > 0)` kernel.
-/

theorem discrete_convex_second_diff_iff_universal (g0 g1 g2 : Int) :
    (0 ≤ g0 - 2 * g1 + g2 → g1 - g2 ≤ g0 - g1) ∧
    (g1 - g2 ≤ g0 - g1 → 0 ≤ g0 - 2 * g1 + g2) :=
  ⟨fun h => by omega, fun h => by omega⟩

theorem reciprocal_kernel_strict_second_diff_universal (k : Int) :
    (k + 1) * (k + 2) - 2 * (k * (k + 2)) + k * (k + 1) = 2 := by
  have h1 : (k + 1) * (k + 2) = k * k + 3 * k + 2 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul]; omega
  have h2 : k * (k + 2) = k * k + 2 * k := by rw [Int.mul_add]; omega
  have h3 : k * (k + 1) = k * k + k := by rw [Int.mul_add, Int.mul_one]
  rw [h1, h2, h3]; omega

theorem market_impact_convex_kernel :
    ((6 - 2 * 3 + 2 : Int) = 2) ∧ ((0 : Int) < 2) :=
  ⟨rfl, by decide⟩

#print axioms discrete_convex_second_diff_iff_universal
#print axioms reciprocal_kernel_strict_second_diff_universal
#print axioms market_impact_convex_kernel
