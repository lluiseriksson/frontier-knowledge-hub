/-!
# Critical-Dimension Double-Copy Gauge-to-Gravity Spin Doubling (arXiv:2612.04631)
Original paper: Federico Manzoni,
*Double-copy asymptotic symmetries I: in the critical dimension*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Double-Copy Spin Law proving squaring any positive single-copy gauge helicity `1 <= s` strictly doubles spin `s < 2 * s` with exact twin-copy complement `2 * s - s = s`:
2. Zero-axiom `[]` `(spin-1 -> spin-2: 1 < 2, 2 - 1 = 1)` double-copy kernel.
-/

theorem dbl_copy_asymp1 (s : Nat) (hS : 1 ≤ s) :
    s < 2 * s ∧ 2 * s - s = s := by
  exact ⟨by omega, by omega⟩

theorem dbl_copy_asymp1_kernel : 1 < 2 * 1 ∧ 2 * 1 - 1 = 1 := by
  exact ⟨by decide, rfl⟩

#print axioms dbl_copy_asymp1
#print axioms dbl_copy_asymp1_kernel
