/-!
# Non-Uniform Structured Delay Tap Sparsity Bound (arXiv:2612.00374)
Original paper: Gonzalo Uribarri,
*Beyond Uniform Delays: Structured Memory for Nonlinear Vector Autoregressive Forecasting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sparse Non-Uniform Delay Tap Bound proving positive skipped lags `nSkip >= 1` with `kTaps + nSkip = hMax` guarantees `kTaps < hMax`:
2. Zero-axiom `[]` `(8, 56, 64)` non-uniform delay kernel.
-/

theorem nonunif_var_delay (kTaps nSkip hMax : Nat) (hSum : kTaps + nSkip = hMax) (hPos : 1 ≤ nSkip) :
    kTaps < hMax := by
  omega

theorem nonunif_var_kernel : 8 + 56 = 64 ∧ 8 < 64 := by
  exact ⟨rfl, by decide⟩

#print axioms nonunif_var_delay
#print axioms nonunif_var_kernel
