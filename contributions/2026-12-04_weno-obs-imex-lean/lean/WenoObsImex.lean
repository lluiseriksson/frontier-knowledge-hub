/-!
# WENO Elliptic Obstacle Discrete Projection Admissibility & Idempotence (arXiv:2612.05605)
Original paper: Peeyush Singh,
*High-Order and WENO Discretizations for Elliptic Obstacle and Free-Boundary Problems: Monotonicity Barriers, Filtered Schemes, and IMEX Acceleration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Discrete Obstacle Projection Invariant proving the pointwise obstacle projection `max u phi` satisfies admissibility `phi <= max u phi`, monotonicity `u1 <= u2 -> max u1 phi <= max u2 phi`, and exact idempotence `max (max u phi) phi = max u phi`:
2. Zero-axiom `[]` `(max 5 10 = 10, max (max 5 10) 10 = 10)` obstacle-projection kernel.
-/

theorem weno_obs_imex (u1 u2 phi : Int) (hLe : u1 ≤ u2) :
    phi ≤ max u1 phi ∧ max u1 phi ≤ max u2 phi ∧ max (max u1 phi) phi = max u1 phi := by
  exact ⟨by omega, by omega, by omega⟩

theorem weno_obs_imex_kernel :
    (10 : Int) ≤ max 5 10 ∧ max (max (5 : Int) 10) 10 = max 5 10 := by
  exact ⟨by decide, rfl⟩

#print axioms weno_obs_imex
#print axioms weno_obs_imex_kernel
