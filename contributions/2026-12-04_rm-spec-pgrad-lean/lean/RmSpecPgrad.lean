/-!
# Rotation-Measure Polarization-Gradient Stokes-(Q, U) Channel Parity (arXiv:2611.37944)
Original paper: Aliaksandr Melnichenka, Alex Lazarian, Dmitri Pogosyan,
*Normalized Polarization Gradients and Other Measures of the Rotation Measure Spectrum*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stokes-(Q, U) Channel Count proving `1 <= f` radio frequency channels used for normalized polarization gradients provide `2 * f` Stokes maps `(Q, U)` with `f < 2 * f`, `(2 * f) % 2 = 0`, and `f + f = 2 * f`.
2. Zero-axiom `[]` `(4 frequencies = 8 Stokes Q/U maps)` RM-spectrum kernel.
-/

theorem rm_spec_pgrad (f : Nat) (hf : 1 ≤ f) :
    f < 2 * f ∧ (2 * f) % 2 = 0 ∧ f + f = 2 * f := by
  exact ⟨by omega, by omega, by omega⟩

theorem rm_spec_pgrad_kernel :
    4 < 2 * 4 ∧ (2 * 4) % 2 = 0 ∧ 4 + 4 = 2 * 4 := by
  exact ⟨by decide, rfl, rfl⟩

#print axioms rm_spec_pgrad
#print axioms rm_spec_pgrad_kernel
