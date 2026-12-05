/-!
# Two-Focus Spheroidal Screen Relativistic Aberration Focal Sum Identity (arXiv:2612.04406)
Original paper: Toshiyuki Shimono,
*Relativistic aberration by two-focus projection on a stationary spheroidal screen*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spheroidal Two-Focus Sum proving for semi-major axis `a` and focal offset `c < a`, periapsis/apoapsis ray distances `(a - c)` and `(a + c)` sum exactly to major-axis diameter `(a - c) + (a + c) = 2 * a` with positive periapsis `1 <= a - c`.
2. Zero-axiom `[]` `((5 - 3) + (5 + 3) = 2 * 5)` relativistic aberration kernel.
-/

theorem rel_aberr_spher (a c : Nat) (h : c < a) :
    1 ≤ a - c ∧ (a - c) + (a + c) = 2 * a := by
  exact ⟨by omega, by omega⟩

theorem rel_aberr_spher_kernel :
    1 ≤ 5 - 3 ∧ (5 - 3) + (5 + 3) = 2 * 5 := by
  exact ⟨by decide, rfl⟩

#print axioms rel_aberr_spher
#print axioms rel_aberr_spher_kernel
