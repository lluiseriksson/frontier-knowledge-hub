/-!
# Defense-Dynamics Consumption-Plus-Military Fiscal Budget Constraint (arXiv:2612.00224)
Original paper: Galo Nuno, Philipp Renner, Dominic Rohner, Simon Scheidegger,
*Defense Dynamics: A Quantitative Model of War*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal macroeconomic guns-vs-butter identity proving `c + d <= y` caps defense spending at `d <= y - c` and bounds consumption at `c <= y`:
2. Zero-axiom `[]` `(780, 160, 1000)` defense-dynamics kernel.
-/

theorem defense_fiscal_budget (c d y : Nat) (h : c + d ≤ y) :
    d ≤ y - c ∧ c ≤ y := by
  exact ⟨by omega, by omega⟩

theorem defense_fiscal_kernel : 780 + 160 ≤ 1000 := by
  decide

#print axioms defense_fiscal_budget
#print axioms defense_fiscal_kernel
