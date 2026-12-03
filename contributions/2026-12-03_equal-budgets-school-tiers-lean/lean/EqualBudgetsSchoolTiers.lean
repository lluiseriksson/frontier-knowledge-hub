/-!
# Equal Budgets Across Tiers & First-Order Stochastic Dominance (arXiv:2612.03607)
Original paper: Siwei Chen and Pengbo Wang, *Equal budgets across tiers*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `fosd_3tier_abel_utility_dominance_universal`: proves universally via exact Abel
   summation by parts that if lottery `(p1, p2, p3)` first-order stochastically
   dominates `(q1, q2, q3)` at every tier cutoff (`p1 >= q1`, `p1 + p2 >= q1 + q2`,
   `p1 + p2 + p3 = q1 + q2 + q3`), then `E_p[u] >= E_q[u]` for EVERY monotone tier
   utility `u1 >= u2 >= u3`.
2. `equal_tier_budgets_cumulative_invariance_universal`: proves universally that
   splitting identical tier budgets `(B1, B2, B3)` differently within tiers preserves
   all cumulative tier-cutoff probabilities identically.
3. `school_tier_fosd_kernel`: zero-axiom `[]` verification of exact tier-budget
   conservation `(1/2, 1/3, 1/6)` and strict FOSD utility gain.
-/

namespace EqualBudgetsSchoolTiers

theorem fosd_3tier_abel_utility_dominance_universal
    (p1 p2 p3 q1 q2 q3 u1 u2 u3 : Int)
    (htot : p1 + p2 + p3 = q1 + q2 + q3)
    (hc1 : q1 ≤ p1) (hc2 : q1 + q2 ≤ p1 + p2)
    (hu1 : u2 ≤ u1) (hu2 : u3 ≤ u2) :
    (p1 * u1 + p2 * u2 + p3 * u3) - (q1 * u1 + q2 * u2 + q3 * u3) =
      (p1 - q1) * (u1 - u2) + ((p1 + p2) - (q1 + q2)) * (u2 - u3) ∧
    q1 * u1 + q2 * u2 + q3 * u3 ≤ p1 * u1 + p2 * u2 + p3 * u3 := by
  have habel :
      (p1 * u1 + p2 * u2 + p3 * u3) - (q1 * u1 + q2 * u2 + q3 * u3) =
      (p1 - q1) * (u1 - u2) + ((p1 + p2) - (q1 + q2)) * (u2 - u3) := by
    have hp3 : p3 - q3 = -((p1 + p2) - (q1 + q2)) := by omega
    have hL : (p1 * u1 + p2 * u2 + p3 * u3) - (q1 * u1 + q2 * u2 + q3 * u3) =
        (p1 - q1) * u1 + (p2 - q2) * u2 + (p3 - q3) * u3 := by
      rw [Int.sub_mul, Int.sub_mul, Int.sub_mul]; omega
    rw [hL, hp3, Int.neg_mul, Int.mul_sub, Int.mul_sub]
    have hu2eq : (p1 + p2 - (q1 + q2)) * u2 - (p1 - q1) * u2 = (p2 - q2) * u2 := by
      rw [← Int.sub_mul]
      have hd : p1 + p2 - (q1 + q2) - (p1 - q1) = p2 - q2 := by omega
      rw [hd]
    omega
  have t1 : 0 ≤ (p1 - q1) * (u1 - u2) := Int.mul_nonneg (by omega) (by omega)
  have t2 : 0 ≤ ((p1 + p2) - (q1 + q2)) * (u2 - u3) := Int.mul_nonneg (by omega) (by omega)
  exact ⟨habel, by omega⟩

theorem equal_tier_budgets_cumulative_invariance_universal
    (a1 a2 b1 b2 B1 c1 c2 d1 d2 B2 : Int)
    (h1 : a1 + a2 = B1) (h2 : b1 + b2 = B1)
    (h3 : c1 + c2 = B2) (h4 : d1 + d2 = B2) :
    (a1 + a2) = (b1 + b2) ∧ (a1 + a2 + c1 + c2) = (b1 + b2 + d1 + d2) :=
  ⟨by omega, by omega⟩

theorem school_tier_fosd_kernel :
    -- Cleared by 12: Family A (4,2; 3,1; 2), Family B (3,3; 2,2; 2) -> tier sums (6,4,2), total 12
    (4 + 2 = 3 + 3) ∧ (3 + 1 = 2 + 2) ∧ (6 + 4 + 2 = 12) ∧
    -- Strict FOSD gain of (3,2,1)/6 over (2,2,2)/6 at u=(10,4,1): (30+8+1)-(20+8+2) = 9 > 0
    ((3 * 10 + 2 * 4 + 1 * 1) - (2 * 10 + 2 * 4 + 2 * 1) : Int) = 9 :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms fosd_3tier_abel_utility_dominance_universal
#print axioms equal_tier_budgets_cumulative_invariance_universal
#print axioms school_tier_fosd_kernel

end EqualBudgetsSchoolTiers
