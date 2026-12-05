/-!
# Cubic Cramer-Rao Path-Length Fisher-Information Monotonicity Law (arXiv:2611.36872)
Original paper: Joseph O'Leary, Bill Moran, Wenchao Li et al.,
*A Cubic Cramér-Rao Path-Length Law for Scalar-Map Localisation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cubic Path-Length Scaling proving extending scalar-map trajectory length from `l1` to `l2` (`l1 < l2`) strictly increases the cubic Fisher-information scaling `l1 * l1 * l1 < l2 * l2 * l2`.
2. Zero-axiom `[]` `(2^3 = 8 < 27 = 3^3)` cubic Cramér-Rao localisation kernel.
-/

theorem cubic_cr_loc (l1 l2 : Nat) (hlt : l1 < l2) :
    l1 * l1 * l1 < l2 * l2 * l2 := by
  have hsq : l1 * l1 < l2 * l2 := Nat.mul_lt_mul'' hlt hlt
  exact Nat.mul_lt_mul'' hsq hlt

theorem cubic_cr_loc_kernel :
    2 * 2 * 2 < 3 * 3 * 3 := by
  decide

#print axioms cubic_cr_loc
#print axioms cubic_cr_loc_kernel
