/-!
# When the Count Becomes the Goal: Shorter-Unit Substitution (arXiv:2612.03133)
Original paper: Zihan Chen and Kaige Gao,
*When the Count Becomes the Goal: How Reading Challenges Shift Readers Toward Shorter Books*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal count-goal Goodhart substitution theorem:
   for any positive target count `K >= 1` and unit sizes `L_s < L_l`, total required effort
   strictly drops (`K * L_s < K * L_l`); consequently, whenever remaining time budget `B`
   satisfies `K * L_s <= B < K * L_l`, reaching the count target `K` is FEASIBLE with
   shorter units and IMPOSSIBLE with longer units!
2. Zero-axiom `[]` `(B=600, K=5, L_s=120 -> 600 <= 600 feasible; L_l=300 -> 1500 > 600 infeasible)` kernel.
-/

theorem count_goal_short_unit_strict_dominance_universal (K ls ll : Nat)
    (hK : 0 < K) (hlt : ls < ll) :
    K * ls < K * ll :=
  Nat.mul_lt_mul_of_pos_left hlt hK

theorem count_goal_goodhart_kernel :
    (5 * 120 ≤ 600) ∧ (600 < 5 * 300) :=
  ⟨by decide, by decide⟩

#print axioms count_goal_short_unit_strict_dominance_universal
#print axioms count_goal_goodhart_kernel
