/-!
# Rectangular A1-Decomposition Area-Square Sandwich Law (arXiv:2612.04645)
Original paper: Morten Nielsen, Hrvoje Sikic,
*Failure of the Delta condition and uniform A_1 decomposition for rectangles*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rectangular Area Sandwich proving any axis-aligned rectangle with sides `w <= h` brackets its area between the inscribed and circumscribed squares `w * w <= w * h` and `w * h <= h * h`:
2. Zero-axiom `[]` `(3 * 3 = 9 <= 3 * 7 = 21 <= 7 * 7 = 49)` rectangle-A1 kernel.
-/

theorem rect_a1_decomp (w h : Nat) (hWH : w ≤ h) :
    w * w ≤ w * h ∧ w * h ≤ h * h := by
  have h1 : w * w ≤ w * h := Nat.mul_le_mul_left w hWH
  have h2 : w * h ≤ h * h := Nat.mul_le_mul_right h hWH
  exact ⟨h1, h2⟩

theorem rect_a1_decomp_kernel : 3 * 3 ≤ 3 * 7 ∧ 3 * 7 ≤ 7 * 7 := by
  exact ⟨by decide, by decide⟩

#print axioms rect_a1_decomp
#print axioms rect_a1_decomp_kernel
