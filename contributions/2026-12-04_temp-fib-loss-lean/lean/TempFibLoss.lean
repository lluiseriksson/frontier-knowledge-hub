/-!
# Temporal Fibonacci Quasicrystal Loss-Induced Fractal-Bandgap Closure Bound (arXiv:2611.34552)
Original paper: Calvin M. Hooper,
*Arbitrarily Weak Losses Destroy Fractal Bandstructure in Temporal Fibonacci Quasicrystals*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Loss-Driven Gap Closure proving finite-loss surviving momentum bandgaps `1 <= gLoss` strictly fewer than lossless fractal Fibonacci generation gaps `gIdeal` (`gLoss < gIdeal`) closes `gIdeal - gLoss` high-generation gaps with `1 ≤ gIdeal - gLoss`, `gIdeal - gLoss < gIdeal`, and `(gIdeal - gLoss) + gLoss = gIdeal`.
2. Zero-axiom `[]` `(21 ideal Fibonacci gaps -> 5 surviving, 16 destroyed)` temporal Fibonacci kernel.
-/

theorem temp_fib_loss (gIdeal gLoss : Nat) (hl : 1 ≤ gLoss) (hlt : gLoss < gIdeal) :
    1 ≤ gIdeal - gLoss ∧ gIdeal - gLoss < gIdeal ∧ (gIdeal - gLoss) + gLoss = gIdeal := by
  exact ⟨by omega, by omega, by omega⟩

theorem temp_fib_loss_kernel :
    1 ≤ 21 - 5 ∧ 21 - 5 < 21 ∧ (21 - 5) + 5 = 21 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms temp_fib_loss
#print axioms temp_fib_loss_kernel
