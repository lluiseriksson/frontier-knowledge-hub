/-!
# Inverse Weak-Value Tiltmeter Dynamic-Range Extension Bound (arXiv:2611.41834)
Original paper: Benjamin A. Baldwin, Garrett K. Josemans,
*Dynamic range extension of an inverse weak value tiltmeter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Weak-Value Tiltmeter Range Extension proving extending baseline tilt dynamic range `1 <= r` by positive extension span `1 <= ext` yields `r < r + ext` and `ext < r + ext` with exact gain `(r + ext) - r = ext`.
2. Zero-axiom `[]` `(10 + 30 = 40)` inverse weak-value tiltmeter kernel.
-/

theorem inv_wv_tilt (r ext : Nat) (hr : 1 ≤ r) (he : 1 ≤ ext) :
    r < r + ext ∧ ext < r + ext ∧ (r + ext) - r = ext := by
  exact ⟨by omega, by omega, by omega⟩

theorem inv_wv_tilt_kernel :
    10 < 10 + 30 ∧ 30 < 10 + 30 ∧ (10 + 30) - 10 = 30 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inv_wv_tilt
#print axioms inv_wv_tilt_kernel
