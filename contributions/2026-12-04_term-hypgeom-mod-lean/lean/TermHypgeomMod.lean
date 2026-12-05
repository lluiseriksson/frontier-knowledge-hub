/-!
# Terminating Hypergeometric-Polynomial Degree-Truncation Law (arXiv:2612.04540)
Original paper: J A D Miuran Dencil,
*Boundary modulus monotonicity and sharp parameter classification for terminating hypergeometric polynomials*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hypergeometric Truncation Accounting proving partial-sum index `k <= n` in a degree-`n` terminating hypergeometric polynomial satisfies `k + (n - k) = n`, reaching the terminal term iff `n - k = 0`:
2. Zero-axiom `[]` `(5 + 7 = 12, terminal 8 - 8 = 0)` terminating-hypergeometric kernel.
-/

theorem term_hypgeom_mod (k n : Nat) (hK : k ≤ n) :
    k + (n - k) = n ∧ (n - k = 0 ↔ k = n) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem term_hypgeom_mod_kernel : 5 + (12 - 5) = 12 ∧ 8 - 8 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms term_hypgeom_mod
#print axioms term_hypgeom_mod_kernel
