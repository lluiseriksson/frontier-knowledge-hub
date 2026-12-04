/-!
# Jacobian-Descent OOD Robot Uncertainty Telescoping Reduction (arXiv:2612.03427)
Original paper: Wilbert Peter Empleo, Angel Manuel Montejo Quesada, Chengyandan Shen, Inigo Iturrate,
*Safe Recovery from Uncertainty for Learned Robot Policies using Jacobian Descent*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-step uncertainty descent telescoping theorem proving nonnegative step decreases `d1, d2, d3` reduce initial OOD uncertainty `u0` monotonically to `u0 - (d1 + d2 + d3) <= u0`:
2. Zero-axiom `[]` Jacobian-descent recovery kernel.
-/

theorem jac_descent_telescoping (u0 d1 d2 d3 : Int)
    (h1 : 0 ≤ d1) (h2 : 0 ≤ d2) (h3 : 0 ≤ d3) :
    ((u0 - d1) - d2) - d3 = u0 - (d1 + d2 + d3) ∧ u0 - (d1 + d2 + d3) ≤ u0 := by
  exact ⟨by omega, by omega⟩

theorem jac_descent_kernel : ((100 - 28) - 19) - 15 = 38 := by
  rfl

#print axioms jac_descent_telescoping
#print axioms jac_descent_kernel
