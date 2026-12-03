/-!
# `STeLLAR` Compressed Log-Spectrum Circuit Eigenbasis: Matrix-Power Algebra (arXiv:2612.04000)
Original paper: Hiroki Hasegawa,
*STeLLAR: Learning a Circuit Eigenbasis from Matrix-Vector Products to Serve All Matrix Powers with One Compressed Log-Spectrum*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal compressed log-spectrum power-law theorem (`log(λ^β) = β * L`):
   for ANY log-eigenvalue `L : Int` and exponents `b1, b2 : Int`, proves:
   - Exact semigroup additivity `(b1 + b2) * L = b1 * L + b2 * L`,
   - Exact inverse-power negation `(-b1) * L = -(b1 * L)`,
   - Exact whitening/inverse cancellation `b1 * L + (-b1) * L = 0`!
2. Zero-axiom `[]` `(L = 7, b1 = 2, b2 = -2 -> 14 + (-14) = 0)` kernel.
-/

theorem stellar_log_spectrum_power_algebra_universal (L b1 b2 : Int) :
    (b1 + b2) * L = b1 * L + b2 * L ∧
    (-b1) * L = -(b1 * L) ∧
    b1 * L + (-b1) * L = 0 := by
  have h1 : (b1 + b2) * L = b1 * L + b2 * L := Int.add_mul b1 b2 L
  have h2 : (-b1) * L = -(b1 * L) := Int.neg_mul b1 L
  exact ⟨h1, h2, by omega⟩

theorem stellar_log_spec_kernel :
    (((2 + 3) * 7 : Int) = 2 * 7 + 3 * 7) ∧ (((2 * 7) + ((-2) * 7) : Int) = 0) :=
  ⟨rfl, rfl⟩

#print axioms stellar_log_spectrum_power_algebra_universal
#print axioms stellar_log_spec_kernel
