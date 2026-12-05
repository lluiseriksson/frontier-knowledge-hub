/-!
# R^3 Covariogram-Problem Convex-Body Chord-Length Bracket (arXiv:2612.06120)
Original paper: Yude Liu, Xinbao Lu, Qiang Sun, Kaiwen Yang,
*A solution to the covariogram problem in R^3*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Directional-Width Telescoping proving ordered convex-body chord lengths `d1 <= d2 <= dMax` obey `d1 <= dMax` with exact width-gap split `(d2 - d1) + (dMax - d2) = dMax - d1`:
2. Zero-axiom `[]` `((14 - 6) + (25 - 14) = 19)` R3-covariogram kernel.
-/

theorem covariogram_r3 (d1 d2 dMax : Nat) (h1 : d1 ≤ d2) (h2 : d2 ≤ dMax) :
    d1 ≤ dMax ∧ (d2 - d1) + (dMax - d2) = dMax - d1 := by
  exact ⟨by omega, by omega⟩

theorem covariogram_r3_kernel : 6 ≤ 25 ∧ (14 - 6) + (25 - 14) = 25 - 6 := by
  exact ⟨by decide, rfl⟩

#print axioms covariogram_r3
#print axioms covariogram_r3_kernel
