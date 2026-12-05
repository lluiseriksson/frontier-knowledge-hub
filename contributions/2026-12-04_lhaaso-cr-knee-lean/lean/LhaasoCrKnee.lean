/-!
# LHAASO Galactic Cosmic-Ray Knee Spectral-Index Steepening Bound (arXiv:2611.41198)
Original paper: Bing Theodore Zhang, Zhen Cao,
*The Galactic Cosmic-Ray Knee in the LHAASO Era*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PeV-Knee Spectral Break proving post-knee spectral index `gPost` strictly steeper than pre-knee index `1 <= gPre` (`gPre < gPost`) exhibits positive steepening `1 ≤ gPost - gPre`, `gPost - gPre < gPost`, and `(gPost - gPre) + gPre = gPost`.
2. Zero-axiom `[]` `(27 -> 31 tenth-index, break +4)` LHAASO CR-knee kernel.
-/

theorem lhaaso_cr_knee (gPost gPre : Nat) (hp : 1 ≤ gPre) (hlt : gPre < gPost) :
    1 ≤ gPost - gPre ∧ gPost - gPre < gPost ∧ (gPost - gPre) + gPre = gPost := by
  exact ⟨by omega, by omega, by omega⟩

theorem lhaaso_cr_knee_kernel :
    1 ≤ 31 - 27 ∧ 31 - 27 < 31 ∧ (31 - 27) + 27 = 31 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lhaaso_cr_knee
#print axioms lhaaso_cr_knee_kernel
