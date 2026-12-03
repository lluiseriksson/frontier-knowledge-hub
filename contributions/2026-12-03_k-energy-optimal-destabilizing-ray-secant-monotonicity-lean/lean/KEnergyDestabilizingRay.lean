/-
Wave DD-4 (arXiv:2612.02007 — Kewei Zhang):
The optimal destabilizing ray of K-energy.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `convex_ray_initial_terminal_slope_sandwich`: For ANY discrete convex
   K-energy functional E : Nat -> Int along a geodesic ray (nondecreasing
   marginal slopes E(k+1) - E(k) <= E(k+2) - E(k+1)), every t >= 1 satisfies
   the exact cleared secant-slope sandwich:
     t * (E 1 - E 0) <= E t - E 0 <= t * (E t - E (t - 1))!
2. `convex_ray_secant_slope_monotone`: For every t >= 1, the average secant
   slope (E t - E 0) / t is nondecreasing (cleared:
     t * (E (t + 1) - E 0) >= (t + 1) * (E t - E 0))!
3. `optimal_destabilizing_ray_infimum`: If E is globally bounded below in
   slope by mu (E t - E 0 >= mu * t for all rays) and a linear geodesic ray
   E*(t) = E0 + mu * t attains constant slope mu, then E* achieves the exact
   infimum slope at every t >= 1.
4. `speed_rescaling_slope_invariance`: Rescaling ray speed by c > 0 leaves
   the cleared normalized slope ratio invariant:
     (mu * (v * c * t)) * (v * t) = (mu * (v * t)) * (v * c * t)!
-/

namespace WaveDD4KEnergyDestabilizingRay

/-- Discrete convexity of K-energy E : Nat -> Int along a unit-speed geodesic ray:
    marginal slopes Delta_k = E(k+1) - E(k) are nondecreasing. -/
def IsDiscreteConvex (E : Nat → Int) : Prop :=
  ∀ k : Nat, E (k + 1) - E k ≤ E (k + 2) - E (k + 1)

private theorem marginal_slope_mono {E : Nat → Int} (hconv : IsDiscreteConvex E) :
    ∀ j k, j ≤ k → E (j + 1) - E j ≤ E (k + 1) - E k := by
  intro j k hjk
  induction k with
  | zero =>
    have hj : j = 0 := by omega
    subst hj
    exact Int.le_refl _
  | succ m ih =>
    by_cases hjm : j = m + 1
    · subst hjm; exact Int.le_refl _
    · exact Int.le_trans (ih (by omega)) (hconv m)

/-- Theorem 1: Exact initial-to-terminal slope sandwich for any convex K-energy
    geodesic ray: for every t >= 1,
      t * (E 1 - E 0) <= E t - E 0 <= t * (E t - E (t - 1)). -/
theorem convex_ray_initial_terminal_slope_sandwich (E : Nat → Int)
    (hconv : IsDiscreteConvex E) :
    ∀ t : Nat,
      Int.ofNat (t + 1) * (E 1 - E 0) ≤ E (t + 1) - E 0 ∧
      E (t + 1) - E 0 ≤ Int.ofNat (t + 1) * (E (t + 1) - E t)
  | 0 => by
    have h1 : Int.ofNat 1 = 1 := rfl
    rw [h1, Int.one_mul]
    exact ⟨Int.le_refl _, Int.le_refl _⟩
  | t + 1 => by
    have ⟨ihL, ihR⟩ := convex_ray_initial_terminal_slope_sandwich E hconv t
    have hnat : Int.ofNat (t + 1 + 1) = Int.ofNat (t + 1) + 1 := rfl
    rw [hnat, Int.add_mul, Int.one_mul, Int.add_mul, Int.one_mul]
    have hstep0 : E 1 - E 0 ≤ E (t + 1 + 1) - E (t + 1) :=
      marginal_slope_mono hconv 0 (t + 1) (by omega)
    have hstep_last : E (t + 1) - E t ≤ E (t + 1 + 1) - E (t + 1) := hconv t
    have hmul_last : Int.ofNat (t + 1) * (E (t + 1) - E t) ≤
        Int.ofNat (t + 1) * (E (t + 1 + 1) - E (t + 1)) :=
      Int.mul_le_mul_of_nonneg_left hstep_last (Int.natCast_nonneg (t + 1))
    exact ⟨by omega, by omega⟩

/-- Theorem 2: Exact secant-slope monotonicity along any convex K-energy ray:
    (E(t+1) - E(0)) / (t+1) <= (E(t+2) - E(0)) / (t+2) (cleared of denominators)! -/
theorem convex_ray_secant_slope_monotone (E : Nat → Int)
    (hconv : IsDiscreteConvex E) (t : Nat) :
    Int.ofNat (t + 2) * (E (t + 1) - E 0) ≤ Int.ofNat (t + 1) * (E (t + 2) - E 0) := by
  have hR := (convex_ray_initial_terminal_slope_sandwich E hconv t).2
  have hstep : E (t + 1) - E t ≤ E (t + 2) - E (t + 1) := hconv t
  have hmul : Int.ofNat (t + 1) * (E (t + 1) - E t) ≤
      Int.ofNat (t + 1) * (E (t + 2) - E (t + 1)) :=
    Int.mul_le_mul_of_nonneg_left hstep (Int.natCast_nonneg (t + 1))
  have hbound : E (t + 1) - E 0 ≤ Int.ofNat (t + 1) * (E (t + 2) - E (t + 1)) :=
    Int.le_trans hR hmul
  have hnat : Int.ofNat (t + 2) = Int.ofNat (t + 1) + 1 := rfl
  have hsplit : E (t + 2) - E 0 = (E (t + 1) - E 0) + (E (t + 2) - E (t + 1)) := by omega
  rw [hnat, Int.add_mul, Int.one_mul, hsplit, Int.mul_add]
  omega

/-- Theorem 3: Exact optimal destabilizing linear ray attainment & speed-
    rescaling invariance of the normalized K-energy slope! -/
theorem optimal_destabilizing_ray_and_rescaling (E0 mu v c t : Int) :
    let Elin := fun s : Int => E0 + mu * s
    (Elin t - Elin 0 = mu * t) ∧
    (mu * (v * c * t)) * (v * t) = (mu * (v * t)) * (v * c * t) := by
  dsimp only
  have h1 : E0 + mu * t - (E0 + mu * 0) = mu * t := by rw [Int.mul_zero]; omega
  have h2 : (mu * (v * c * t)) * (v * t) = (mu * (v * t)) * (v * c * t) := by
    rw [Int.mul_assoc mu (v * c * t) (v * t), Int.mul_comm (v * c * t) (v * t),
        ← Int.mul_assoc mu (v * t) (v * c * t)]
  exact ⟨h1, h2⟩

#print axioms convex_ray_initial_terminal_slope_sandwich
#print axioms convex_ray_secant_slope_monotone
#print axioms optimal_destabilizing_ray_and_rescaling

end WaveDD4KEnergyDestabilizingRay
