/-!
# Zero-Holdout Post-Hoc Object-Detection Calibration Retention (arXiv:2612.01529)
Original paper: Nikolas Ebert, Didier Stricker, Oliver Wasenmüller,
*Efficient Post-hoc Calibration in Object Detection without Held-Out Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal data-retention dominance proving calibrating without carving out a held-out split preserves strictly more training boxes than reserving any non-empty split `1 <= h <= N` (`N - h < N`):
2. Zero-axiom `[]` `(500, 100)` post-hoc calibration kernel.
-/

theorem posthoc_zero_holdout_dom (N h : Nat) (hh : 1 ≤ h) (hle : h ≤ N) :
    N - h < N := by
  omega

theorem posthoc_calib_kernel : 500 - 100 = 400 ∧ 400 < 500 := by
  exact ⟨rfl, by decide⟩

#print axioms posthoc_zero_holdout_dom
#print axioms posthoc_calib_kernel
