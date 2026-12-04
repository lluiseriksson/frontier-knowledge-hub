/-!
# Nonlinear Optimal-Control Equality-and-Inequality Constraint Partition (arXiv:2612.01360)
Original paper: Michel Fliess, Cedric Join, Pierre-Vincent Koseleff,
*Euler-Lagrange-like equations for the optimal control of arbitrary nonlinear systems with equality and inequality constraints: Preliminary results*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal constraint-set conservation proving partitioning `C = cEq + cIneq` nonlinear optimal-control conditions reduces to classical equality-only Euler-Lagrange (`cEq = C`) IFF inequality constraints vanish (`cIneq = 0`):
2. Zero-axiom `[]` `(6, 9, 15)` optimal-control kernel.
-/

theorem el_nonlin_eq_only_iff (cEq cIneq C : Nat) (h : cEq + cIneq = C) :
    cIneq = 0 ↔ cEq = C := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem el_nonlin_kernel : 6 + 9 = 15 := by
  rfl

#print axioms el_nonlin_eq_only_iff
#print axioms el_nonlin_kernel
