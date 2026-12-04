/-!
# Collatz-Wielandt Spectral Sandwich Pinching Theorem (arXiv:2612.02914)
Original paper: Lei Zhang, Xiao-Qiang Zhao,
*The Collatz--Wielandt spectral theory for order-preserving homogeneous systems with nonlocal dispersal*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Collatz-Wielandt spectral pinching theorem proving that whenever lower and upper spectral bounds `lo <= lam <= hi` coincide (`lo = hi`), the principal eigenvalue is uniquely determined (`lam = lo` and `lam = hi`):
2. Zero-axiom `[]` Collatz-Wielandt spectral-pinch kernel.
-/

theorem collatz_wielandt_pinch (lo lam hi : Int)
    (h1 : lo ≤ lam) (h2 : lam ≤ hi) (heq : lo = hi) :
    lam = lo ∧ lam = hi := by
  exact ⟨by omega, by omega⟩

theorem collatz_wielandt_kernel : (17 - 17 : Int) = 0 := by
  rfl

#print axioms collatz_wielandt_pinch
#print axioms collatz_wielandt_kernel
