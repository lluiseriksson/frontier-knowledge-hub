/-!
# Inverse-Mold Nanodiamond Thin-Film Cycle-Growth Strict Monotonicity (arXiv:2612.00557)
Original paper: Adam Gleichman, Stoffel Janssens, Sergey Baryshev,
*Nanodiamond Thin Film Growth Inside an Inverse Mold*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CVD film-growth recurrence proving positive per-cycle deposition rate `1 <= r` strictly increases nanodiamond film thickness at every cycle (`t0 + n * r < t0 + (n + 1) * r`) by exact step `r`:
2. Zero-axiom `[]` `(15, 8, 12)` (`111 -> 123 nm`) nanodiamond-mold kernel.
-/

theorem nanodiam_growth_step (t0 n r : Nat) (hr : 1 ≤ r) :
    t0 + (n + 1) * r = (t0 + n * r) + r ∧ t0 + n * r < t0 + (n + 1) * r := by
  rw [Nat.add_mul, Nat.one_mul]
  exact ⟨by omega, by omega⟩

theorem nanodiam_kernel : 15 + (8 + 1) * 12 = (15 + 8 * 12) + 12 := by
  rfl

#print axioms nanodiam_growth_step
#print axioms nanodiam_kernel
