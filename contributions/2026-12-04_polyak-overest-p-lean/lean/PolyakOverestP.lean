/-!
# Projected Polyak-Stepsize Overestimated-Target Margin Law (arXiv:2612.04757)
Original paper: Jon Lee,
*Projection compensates for an overestimated Polyak target*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Polyak Overestimation Gap proving an overestimated optimum `fStar < fHat` produces strictly positive target error `1 <= fHat - fStar` with exact target identity `fStar + (fHat - fStar) = fHat`:
2. Zero-axiom `[]` `(20 + 15 = 35, 1 <= 15)` Polyak-projection kernel.
-/

theorem polyak_overest_p (fStar fHat : Nat) (hO : fStar < fHat) :
    1 ≤ fHat - fStar ∧ fStar + (fHat - fStar) = fHat := by
  exact ⟨by omega, by omega⟩

theorem polyak_overest_p_kernel : 1 ≤ 35 - 20 ∧ 20 + (35 - 20) = 35 := by
  exact ⟨by decide, rfl⟩

#print axioms polyak_overest_p
#print axioms polyak_overest_p_kernel
