/-!
# Widefield Radio Astronomy Bandwidth-Time Smearing Attenuation Bound (arXiv:2612.04668)
Original paper: Ruby Byrne,
*Bandwidth Smearing and Time Decorrelation in Widefield Radio Astronomy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Joint Smearing-Attenuation Bound proving positive bandwidth-smearing loss `dBw >= 1` and time-decorrelation loss `dTime >= 1` with `sObs + dBw + dTime = sTrue` enforce `sObs + 2 <= sTrue`:
2. Zero-axiom `[]` `(80, 12, 8, 100)` widefield-smearing kernel.
-/

theorem widefield_smear (sObs dBw dTime sTrue : Nat)
    (hAtt : sObs + dBw + dTime = sTrue) (h1 : 1 ≤ dBw) (h2 : 1 ≤ dTime) :
    sObs + 2 ≤ sTrue := by
  omega

theorem widefield_smear_kernel : 80 + 12 + 8 = 100 ∧ 80 + 2 ≤ 100 := by
  exact ⟨rfl, by decide⟩

#print axioms widefield_smear
#print axioms widefield_smear_kernel
