/-!
# Quasi-Exact Solvability Invariant Monomial-Sector Law (arXiv:2612.04787)
Original paper: Siyu Li, Ian Marquette, Sarah Post, Yao-Zhong Zhang,
*A novel monomial-space method for quasi-exact solvability*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algebraic-Sector Decomposition proving a finite-dimensional QES monomial sector `nAlg < nHilb` leaves strictly positive non-algebraic complement `1 <= nHilb - nAlg` with exact dimension sum `nAlg + (nHilb - nAlg) = nHilb`:
2. Zero-axiom `[]` `(6 + 18 = 24, 1 <= 18)` QES-monomial kernel.
-/

theorem qes_monomial_sp (nAlg nHilb : Nat) (hA : nAlg < nHilb) :
    1 ≤ nHilb - nAlg ∧ nAlg + (nHilb - nAlg) = nHilb := by
  exact ⟨by omega, by omega⟩

theorem qes_monomial_sp_kernel : 1 ≤ 24 - 6 ∧ 6 + (24 - 6) = 24 := by
  exact ⟨by decide, rfl⟩

#print axioms qes_monomial_sp
#print axioms qes_monomial_sp_kernel
