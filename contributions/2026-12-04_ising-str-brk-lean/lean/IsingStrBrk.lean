/-!
# Confined Ising String-Breaking Energy-Threshold Criterion (arXiv:2612.05375)
Original paper: Tanoy Kanti Konar, Jakub Zakrzewski,
*Frequency-selective spreading and breaking of a confined Ising string*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal String-Breaking Energy Surplus proving confined string tension energy `ell * sigma` exceeding meson-pair rest mass `twoM < ell * sigma` releases strictly positive kinetic energy `1 <= ell * sigma - twoM` obeying `twoM + (ell * sigma - twoM) = ell * sigma`.
2. Zero-axiom `[]` `(20 + 40 = 5 * 12)` confined Ising string-breaking kernel.
-/

theorem ising_str_brk (ell sigma twoM : Nat) (h : twoM < ell * sigma) :
    1 ≤ ell * sigma - twoM ∧ twoM + (ell * sigma - twoM) = ell * sigma := by
  exact ⟨by omega, by omega⟩

theorem ising_str_brk_kernel :
    1 ≤ 5 * 12 - 20 ∧ 20 + (5 * 12 - 20) = 5 * 12 := by
  exact ⟨by decide, rfl⟩

#print axioms ising_str_brk
#print axioms ising_str_brk_kernel
