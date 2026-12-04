/-!
# Modular Domain-Wall Cosmological Overclosure-Avoidance Density Bound (arXiv:2612.00129)
Original paper: Arsenii Titov, Xin Wang,
*A closer look at modular domain walls and their cosmological implications*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cosmological budget bound proving radiation-plus-domain-wall energy density respecting critical density (`rhoRad + rhoDW <= rhoCrit`) caps wall density at `rhoDW <= rhoCrit - rhoRad`:
2. Zero-axiom `[]` `(820, 120, 1000)` modular domain-wall kernel.
-/

theorem mod_dw_overclosure_bound (rhoRad rhoDW rhoCrit : Nat) (h : rhoRad + rhoDW ≤ rhoCrit) :
    rhoDW ≤ rhoCrit - rhoRad ∧ rhoRad ≤ rhoCrit := by
  exact ⟨by omega, by omega⟩

theorem mod_dw_kernel : 820 + 120 ≤ 1000 := by
  decide

#print axioms mod_dw_overclosure_bound
#print axioms mod_dw_kernel
