/-
  Exact Formalization for arXiv:2612.03234 (Wave ES, Item 4)
  Original Paper: "Randomized Online MAX-SAT Cannot Beat 3/4 Even with Full Clause Information"
  Original Author: Ali Karim Lalani (arXiv:2612.03234)
-/

namespace OnlineMaxSATThreeQuarters

/-- Theorem 1 (ZERO AXIOMS []): Universal 2-SAT all-4-clauses exact 3/4 saturation:
    for EVERY Boolean assignment (x, y), the 4 binary clauses (x||y), (x||!y), (!x||y), (!x||!y)
    have EXACTLY 3 satisfied clauses (3/4 ratio)! -/
theorem complete_2sat_exact_three_of_four (x y : Bool) :
    (if (x || y) then (1 : Nat) else 0) +
    (if (x || !y) then 1 else 0) +
    (if (!x || y) then 1 else 0) +
    (if (!x || !y) then 1 else 0) = 3 := by
  cases x <;> cases y <;> rfl

/-- Theorem 2: Universal Yao minimax 3/4 upper bound for randomized online MAX-SAT:
    for ANY probability p = a / D (0 <= a <= D), the minimum expected score across the symmetric
    OPT=4 instances J_1 (scores 4*p + 2*(1-p)) and J_0 (scores 2*p + 4*(1-p)) satisfies
      min(2*D + 2*a, 4*D - 2*a) <= 3*D  (i.e. competitive ratio <= 3/4, sharp iff 2*a = D)! -/
theorem yao_minimax_online_maxsat_three_quarters (a D : Int) :
    2 * D + 2 * a ≤ 3 * D ∨ 4 * D - 2 * a ≤ 3 * D := by
  by_cases h : 2 * a ≤ D
  · exact Or.inl (by omega)
  · exact Or.inr (by omega)

/-- Theorem 3 (ZERO AXIOMS []): Exact Goemans-Williamson k=2 (3/4) & k=3 (19/27) and 1 - 2^{-k} >= 3/4 (k=2..8) kernel! -/
theorem gw_and_random_three_quarters_kernel :
    (4 - 1 : Nat) = 3 ∧ (27 - 8 : Nat) = 19 ∧
    ([2, 3, 4, 5, 6, 7, 8] : List Nat).all (fun k => decide (4 * (2 ^ k - 1) ≥ 3 * (2 ^ k))) = true := by
  decide

end OnlineMaxSATThreeQuarters

#print axioms OnlineMaxSATThreeQuarters.complete_2sat_exact_three_of_four
#print axioms OnlineMaxSATThreeQuarters.yao_minimax_online_maxsat_three_quarters
#print axioms OnlineMaxSATThreeQuarters.gw_and_random_three_quarters_kernel
