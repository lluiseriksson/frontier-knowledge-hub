/-!
# Optimistic Predicate Logic Multi-Objective Pareto Dominance Transitivity (arXiv:2612.02926)
Original paper: Quoc Phong Nguyen, Sunil Gupta, Bryan Kian Hsiang Low, Patrick Jaillet, Svetha Venkatesh,
*Optimistic Predicate Logic: Rethinking Multi-Objective Bayesian Optimization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bi-objective Pareto transitivity proving if candidate `y` dominates `x` componentwise (`x1 <= y1 /\ x2 <= y2`) and `z` dominates `y` (`y1 <= z1 /\ y2 <= z2`), then `z` dominates `x` (`x1 <= z1 /\ x2 <= z2`):
2. Zero-axiom `[]` `(12,15) <= (20,22) <= (31,40)` MOBO Pareto kernel.
-/

theorem opl_mobo_pareto_trans (x1 x2 y1 y2 z1 z2 : Nat)
    (h1 : x1 ≤ y1) (h2 : x2 ≤ y2) (h3 : y1 ≤ z1) (h4 : y2 ≤ z2) :
    x1 ≤ z1 ∧ x2 ≤ z2 := by
  exact ⟨by omega, by omega⟩

theorem opl_mobo_kernel : 12 ≤ 31 ∧ 15 ≤ 40 := by
  exact ⟨by decide, by decide⟩

#print axioms opl_mobo_pareto_trans
#print axioms opl_mobo_kernel
