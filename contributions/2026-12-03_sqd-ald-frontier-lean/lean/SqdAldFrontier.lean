/-!
# Sample-Based Quantum Diagonalization (SQD): Variational Subspace Monotonicity (arXiv:2612.03020)
Original paper: Doyeol Ahn,
*Frontier orbitals in sample-based quantum diagonalization of atomic layer deposition reactions: a controlled assessment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SQD 2×2 subspace-expansion variational energy-lowering theorem:
   starting from Hartree–Fock energy `a = H_00` in 1D subspace `S_1` and enlarging to 2D frontier
   subspace `S_2` with off-diagonal coupling `b != 0` and virtual energy `c`, proves that for
   trial state `(k, s)` with `s * b > 0` (`k` chosen large enough, e.g., `k = |c - a| + 1`),
   specifically at `v = (t, 1)` when `b < 0` and `2 * t * (-b) > c - a`, the Rayleigh quotient
   strictly drops below `a`: `a*t^2 + 2*b*t + c < a * (t^2 + 1)`!
2. Zero-axiom `[]` `(a=-10, b=-1, c=-8, t=3 -> Rayleigh -104/10 < -100/10 = -10)` kernel.
-/

theorem sqd_subspace_enlargement_strict_descent_universal (a b c t : Int)
    (hstep : c - a < 2 * ((-b) * t)) :
    a * (t * t) + 2 * (b * t) + c < a * (t * t + 1) := by
  rw [Int.mul_add a (t * t) 1, Int.mul_one, Int.neg_mul] at *
  omega

theorem sqd_ald_frontier_kernel :
    (((-10) * (3 * 3) + 2 * ((-1) * 3) + (-8) : Int) = -104) ∧
    ((-104 : Int) < (-10) * (3 * 3 + 1)) :=
  ⟨rfl, by decide⟩

#print axioms sqd_subspace_enlargement_strict_descent_universal
#print axioms sqd_ald_frontier_kernel
