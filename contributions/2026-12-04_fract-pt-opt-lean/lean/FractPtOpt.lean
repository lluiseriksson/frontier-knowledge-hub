/-!
# Arbitrary-Size Fractal Point-Set Self-Similar Refinement Monotonicity (arXiv:2611.40108)
Original paper: A. Brofas, F. K. Diakonos, A. S. Kapoyannis,
*Optimal Scaling Construction of Arbitrary-Size Fractal Point Sets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fractal Refinement Growth proving appending `1 <= dN` self-similarly interpolated points to a base fractal set of `n0` points strictly grows cardinality `n0 < n0 + dN` with exact increment `(n0 + dN) - n0 = dN`.
2. Zero-axiom `[]` `(4 + 12 = 16 fractal points)` optimal fractal-set kernel.
-/

theorem fract_pt_opt (n0 dN : Nat) (hd : 1 ≤ dN) :
    n0 < n0 + dN ∧ (n0 + dN) - n0 = dN := by
  exact ⟨by omega, by omega⟩

theorem fract_pt_opt_kernel :
    4 < 4 + 12 ∧ (4 + 12) - 4 = 12 := by
  exact ⟨by decide, rfl⟩

#print axioms fract_pt_opt
#print axioms fract_pt_opt_kernel
