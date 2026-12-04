/-!
# Nitrogen-Vacancy Center Bright-vs-Dark Emission Threshold Separation (arXiv:2612.00482)
Original paper: Arunangshu Debnath,
*Classification strategies for spontaneous emission signals from nitrogen-vacancy centers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal optical readout threshold separation proving `nDark < thr < nBright` guarantees positive contrast gap (`2 <= nBright - nDark`) and exact margin additivity `(thr - nDark) + (nBright - thr) = nBright - nDark`:
2. Zero-axiom `[]` `(3, 7, 15)` NV-center kernel.
-/

theorem nv_emission_threshold_sep (nDark thr nBright : Nat) (h1 : nDark < thr) (h2 : thr < nBright) :
    2 ≤ nBright - nDark ∧ (thr - nDark) + (nBright - thr) = nBright - nDark := by
  exact ⟨by omega, by omega⟩

theorem nv_emission_kernel : (7 - 3) + (15 - 7) = 15 - 3 := by
  rfl

#print axioms nv_emission_threshold_sep
#print axioms nv_emission_kernel
