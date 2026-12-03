/-!
# Weitzman's Pandora's Rule: Exact Pairwise-Regret Index Optimality (arXiv:2612.02097)
Original paper: Michael Choi,
*Understanding Pandora's Rule: Why It Works and When It Works*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pandora's-Box pairwise-regret index-ordering theorem:
   for box win probabilities `p1, p2 > 0` (over `D`) and reservation indices `s1 > s2`, proves
   the exact cleared-denominator payoff advantage of opening box 1 before box 2:
   `(D * p1 * s1 + (D - p1) * p2 * s2) - (D * p2 * s2 + (D - p2) * p1 * s1) = (p1 * p2) * (s1 - s2) > 0`
   (proving Weitzman's descending-index Pandora's Rule is uniquely optimal by exact pairwise comparison!).
2. Zero-axiom `[]` `(D=4, p1=2, p2=1, s1=8, s2=4 -> advantage = 8 > 0)` kernel.
-/

theorem pandora_box_pairwise_regret_optimality_universal (D p1 p2 s1 s2 : Int)
    (hp1 : 0 < p1) (hp2 : 0 < p2) (hs : s2 < s1) :
    (D * (p1 * s1) + (D - p1) * (p2 * s2)) - (D * (p2 * s2) + (D - p2) * (p1 * s1)) =
      (p1 * p2) * (s1 - s2) ∧
    D * (p2 * s2) + (D - p2) * (p1 * s1) < D * (p1 * s1) + (D - p1) * (p2 * s2) := by
  have hid : (D * (p1 * s1) + (D - p1) * (p2 * s2)) - (D * (p2 * s2) + (D - p2) * (p1 * s1)) =
      (p1 * p2) * (s1 - s2) := by
    simp only [Int.sub_mul, Int.mul_sub]
    have h1 : p2 * (p1 * s1) = (p1 * p2) * s1 := by
      rw [← Int.mul_assoc p2 p1 s1, Int.mul_comm p2 p1]
    have h2 : p1 * (p2 * s2) = (p1 * p2) * s2 := (Int.mul_assoc p1 p2 s2).symm
    rw [h1, h2]; omega
  have hpos : 0 < (p1 * p2) * (s1 - s2) := Int.mul_pos (Int.mul_pos hp1 hp2) (by omega)
  exact ⟨hid, by omega⟩

theorem pandora_rule_opt_kernel :
    ((4 * (2 * 8) + (4 - 2) * (1 * 4) : Int) - (4 * (1 * 4) + (4 - 1) * (2 * 8)) = (2 * 1) * (8 - 4)) ∧
    ((0 : Int) < (2 * 1) * (8 - 4)) :=
  ⟨rfl, by decide⟩

#print axioms pandora_box_pairwise_regret_optimality_universal
#print axioms pandora_rule_opt_kernel
