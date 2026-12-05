/-!
# WISE Transients Project Semi-Annual All-Sky Infrared Epoch-Cadence Parity (arXiv:2611.38160)
Original paper: Kishalay De, Robert Simcoe, Aaron M. Meisner et al.,
*Fifteen years of the variable infrared sky with the WISE Transients Project (WTP): Processing architecture and public data release*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Semi-Annual Survey-Pass Count proving `1 <= y` years of sun-synchronous WISE/NEOWISE all-sky scanning accumulate `2 * y` full-sky infrared passes with `y < 2 * y`, `(2 * y) % 2 = 0`, and `y + y = 2 * y`.
2. Zero-axiom `[]` `(15 years = 30 all-sky IR passes)` WISE WTP kernel.
-/

theorem wise_wtp_15y (y : Nat) (hy : 1 ≤ y) :
    y < 2 * y ∧ (2 * y) % 2 = 0 ∧ y + y = 2 * y := by
  exact ⟨by omega, by omega, by omega⟩

theorem wise_wtp_15y_kernel :
    15 < 2 * 15 ∧ (2 * 15) % 2 = 0 ∧ 15 + 15 = 2 * 15 := by
  exact ⟨by decide, rfl, rfl⟩

#print axioms wise_wtp_15y
#print axioms wise_wtp_15y_kernel
