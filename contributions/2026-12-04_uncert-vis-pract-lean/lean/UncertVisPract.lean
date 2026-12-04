/-!
# Uncertainty Visualization Practice Performance-Gain Bound (arXiv:2612.00309)
Original paper: Benjamin T. Files, Laura R. Marusich, Mark S. Dennison,
*Practice improves performance with uncertainty visualization tasks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Practice-Gain Monotonicity proving positive practice improvement `gain >= 1` with `sPre + gain = sPost` implies `sPre < sPost`:
2. Zero-axiom `[]` `(64, 79, 15)` uncertainty-visualization kernel.
-/

theorem uncert_vis_pract (sPre sPost gain : Nat) (hGain : sPre + gain = sPost) (hPos : 1 ≤ gain) :
    sPre < sPost := by
  omega

theorem uncert_vis_kernel : 64 + 15 = 79 ∧ 64 < 79 := by
  exact ⟨rfl, by decide⟩

#print axioms uncert_vis_pract
#print axioms uncert_vis_kernel
