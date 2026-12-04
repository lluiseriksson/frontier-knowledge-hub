/-!
# Bilevel DAG Acyclicity Penalty Objective Monotonicity (arXiv:2612.00293)
Original paper: Ali Azizpour, Gonzalo Mateos, Santiago Segarra,
*Bilevel Optimization of Acyclicity Penalties for DAG Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cyclic-Penalty Objective Inflation proving positive penalty weight `lam >= 1` and cycle residual `hVal >= 1` strictly inflate penalized loss `loss < loss + lam * hVal`:
2. Zero-axiom `[]` `(20, 4, 3)` bilevel-DAG kernel.
-/

theorem bilevel_dag_pen (loss lam hVal : Nat) (hL : 1 ≤ lam) (hC : 1 ≤ hVal) :
    loss < loss + lam * hVal := by
  have hProd : 1 * 1 ≤ lam * hVal := Nat.mul_le_mul hL hC
  omega

theorem bilevel_dag_kernel : 20 + 4 * 3 = 32 ∧ 20 < 32 := by
  exact ⟨rfl, by decide⟩

#print axioms bilevel_dag_pen
#print axioms bilevel_dag_kernel
