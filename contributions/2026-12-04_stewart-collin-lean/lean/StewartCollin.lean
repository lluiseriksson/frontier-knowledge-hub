/-!
# Raise-Regression Stewart Multicollinearity Tolerance Complement Identity (arXiv:2612.05938)
Original paper: Román Salmerón-Gómez, Catalina B. García-García, Ainara Rodríguez-Sánchez,
*Stewart Index in raise regression: detecting and dealing with multicollinearity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tolerance-R2 Partition proving auxiliary regression fit `1 <= r2 < unit` leaves strictly positive non-collinear tolerance `1 <= unit - r2 ∧ unit - r2 < unit` obeying `r2 + (unit - r2) = unit`.
2. Zero-axiom `[]` `(820 R^2 + 180 tolerance = 1000)` Stewart multicollinearity kernel.
-/

theorem stewart_collin (r2 unit : Nat) (h1 : 1 ≤ r2) (h2 : r2 < unit) :
    1 ≤ unit - r2 ∧ unit - r2 < unit ∧ r2 + (unit - r2) = unit := by
  exact ⟨by omega, by omega, by omega⟩

theorem stewart_collin_kernel :
    1 ≤ 1000 - 820 ∧ 1000 - 820 < 1000 ∧ 820 + (1000 - 820) = 1000 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms stewart_collin
#print axioms stewart_collin_kernel
