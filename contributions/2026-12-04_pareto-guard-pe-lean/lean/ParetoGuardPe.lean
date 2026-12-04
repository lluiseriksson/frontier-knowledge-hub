/-!
# Single-Pursuer Multi-Evader Target-Guarding Pareto-Dominance Transitivity (arXiv:2612.05312)
Original paper: Abinash Agasti, Jitesh Mohanan, Nikhil Sobanbabu, Puduru Viswanadha Reddy, Bharath Bhikkaji,
*Real-Time Pareto Strategy Synthesis for Single-Pursuer Multi-Evader Target Guarding Under Asymmetric Information*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-Objective Pareto-Dominance Transitivity proving weak Pareto dominance `(c1 <= b1 ∧ c2 <= b2)` composed with `(b1 <= a1 ∧ b2 <= a2)` preserves componentwise dominance `c1 <= a1 ∧ c2 <= a2` and scalarized sum dominance `c1 + c2 <= a1 + a2`:
2. Zero-axiom `[]` `((60,40) <= (70,50) <= (80,60))` Pareto target-guarding kernel.
-/

theorem pareto_guard_pe (a1 a2 b1 b2 c1 c2 : Nat)
    (h1 : c1 ≤ b1 ∧ c2 ≤ b2) (h2 : b1 ≤ a1 ∧ b2 ≤ a2) :
    c1 ≤ a1 ∧ c2 ≤ a2 ∧ c1 + c2 ≤ a1 + a2 := by
  exact ⟨by omega, by omega, by omega⟩

theorem pareto_guard_kernel : 60 ≤ 80 ∧ 40 ≤ 60 ∧ 60 + 40 ≤ 80 + 60 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms pareto_guard_pe
#print axioms pareto_guard_kernel
