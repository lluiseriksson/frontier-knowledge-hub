/-
Wave RY Item 2 — arXiv:2612.01327 [eess.IV]
Original paper: Marc Windsheimer, Simon Deniffel, Andre Kaup,
  "Task-Adaptive Local Rate Control for Neural Video Coding for Machines"
Our constructive formalization: exact bit-budget conservation under ROI-vs-background
reallocation and strictly positive weighted machine-task utility gain (wFg - wBg) * delta.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem roi_bit_budget_conserved (bFg bBg delta : Nat) (h : delta ≤ bBg) :
    (bFg + delta) + (bBg - delta) = bFg + bBg := by
  omega

theorem roi_reallocation_utility_gain (wFg wBg bFg bBg delta : Nat)
    (hw : wBg < wFg) (hbg : delta ≤ bBg) (hd : 0 < delta) :
    wFg * bFg + wBg * bBg < wFg * (bFg + delta) + wBg * (bBg - delta) := by
  have h1 : wFg * (bFg + delta) = wFg * bFg + wFg * delta := Nat.mul_add wFg bFg delta
  have h2 : wBg * (bBg - delta) + wBg * delta = wBg * bBg := by
    rw [← Nat.mul_add]
    have hs : bBg - delta + delta = bBg := by omega
    rw [hs]
  have h3 : wBg * delta < wFg * delta := Nat.mul_lt_mul_of_pos_right hw hd
  omega

#print axioms roi_bit_budget_conserved
#print axioms roi_reallocation_utility_gain

theorem vcm_roi_bitalloc_kernel : 9 * 400 + 1 * 600 < 9 * (400 + 250) + 1 * (600 - 250) := by decide
#print axioms vcm_roi_bitalloc_kernel
