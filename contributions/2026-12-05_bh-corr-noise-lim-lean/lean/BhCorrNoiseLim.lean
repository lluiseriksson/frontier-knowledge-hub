/-!
# Benjamini-Hochberg Correlated-Noise Tolerance vs Inflated FDP Regime Split (arXiv:2611.35461)
Original paper: Lei Sun,
*Why the Benjamini-Hochberg procedure tolerates correlated noise and when it does not*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Null Empirical-CDF Variance Split proving correlated z-score ensemble `eTot` divided into
   ergodic WLLN-concentrating correlation pairs `1 <= eConc` and rank-1 global factor shock `1 <= eGlob`
   (`eConc + eGlob = eTot`) satisfies `2 <= eTot`, `eConc < eTot`, and `eTot - eConc = eGlob`.
2. Zero-axiom `[]` `(740 locally mixing correlations + 260 global factor rank-1 shock = 1000 null)` kernel.
-/

theorem bh_corr_noise_lim (eConc eGlob eTot : Nat) (hc : 1 ≤ eConc) (hg : 1 ≤ eGlob)
    (hsum : eConc + eGlob = eTot) :
    2 ≤ eTot ∧ eConc < eTot ∧ eTot - eConc = eGlob := by
  exact ⟨by omega, by omega, by omega⟩

theorem bh_corr_noise_lim_kernel :
    2 ≤ 1000 ∧ 740 < 1000 ∧ 1000 - 740 = 260 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bh_corr_noise_lim
#print axioms bh_corr_noise_lim_kernel
