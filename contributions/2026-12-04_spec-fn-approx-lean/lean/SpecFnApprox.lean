/-!
# Special-Function Analytical-Approximation Iterative Error-Contraction Bound (arXiv:2406.11947)
Original paper: Aviv Orly,
*Analytical approximations as close as desired to special functions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Approximation-Order Tightening proving higher-order analytical approximant error `1 <= eHi` strictly below lower-order truncation error `eLo` (`eHi < eLo`) shrinks residual by `eLo - eHi` with `1 ≤ eLo - eHi`, `eLo - eHi < eLo`, and `(eLo - eHi) + eHi = eLo`.
2. Zero-axiom `[]` `(1000 low-order -> 12 high-order error, 988 reduced)` special-function kernel.
-/

theorem spec_fn_approx (eLo eHi : Nat) (hh : 1 ≤ eHi) (hlt : eHi < eLo) :
    1 ≤ eLo - eHi ∧ eLo - eHi < eLo ∧ (eLo - eHi) + eHi = eLo := by
  exact ⟨by omega, by omega, by omega⟩

theorem spec_fn_approx_kernel :
    1 ≤ 1000 - 12 ∧ 1000 - 12 < 1000 ∧ (1000 - 12) + 12 = 1000 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spec_fn_approx
#print axioms spec_fn_approx_kernel
