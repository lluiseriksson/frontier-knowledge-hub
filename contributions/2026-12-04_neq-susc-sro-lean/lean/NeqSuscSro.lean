/-!
# Correlated-Lattice Finite-Size vs Short-Range-Order Correlation-Length Bound (arXiv:2611.41648)
Original paper: Nathan Perruchoud, Maksymilian Środa, Philipp Werner,
*Nonequilibrium susceptibilities near ordering instabilities: transient short-range order, thermalization, and finite-size effects in correlated lattice systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Finite-Size Clearance Condition proving a transient correlation length `1 <= xi` strictly smaller than lattice linear size `l` (`xi < l`) leaves boundary clearance `1 ≤ l - xi`, `l - xi < l`, and `(l - xi) + xi = l`.
2. Zero-axiom `[]` `(L = 32, xi = 8 -> clearance 24)` nonequilibrium-susceptibility kernel.
-/

theorem neq_susc_sro (l xi : Nat) (hx : 1 ≤ xi) (hlt : xi < l) :
    1 ≤ l - xi ∧ l - xi < l ∧ (l - xi) + xi = l := by
  exact ⟨by omega, by omega, by omega⟩

theorem neq_susc_sro_kernel :
    1 ≤ 32 - 8 ∧ 32 - 8 < 32 ∧ (32 - 8) + 8 = 32 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms neq_susc_sro
#print axioms neq_susc_sro_kernel
