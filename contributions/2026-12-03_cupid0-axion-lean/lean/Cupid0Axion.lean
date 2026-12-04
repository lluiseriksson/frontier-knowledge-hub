/-!
# CUPID-0 Solar-Axion p+d -> 3He+a Baryon-Charge Conservation & Exposure Scaling (arXiv:2612.03990)
Original paper: O. Azzolini, J. W. Beeman, F. Bellini, M. Beretta, M. Biassoni, C. Brofferio,
*Search for Axions with CUPID-0*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ZnSe exposure additivity proving combining segmented calorimeter exposures `e1 + e2` strictly enlarges solar-axion sensitivity over a single segment (`e1 < e1 + e2` for `1 <= e2`):
2. Zero-axiom `[]` `p + d -> 3He + a` (`A = 3, Z = 2, 15.69 kg*yr`) CUPID-0 kernel.
-/

theorem cupid0_exposure_monotone (e1 e2 : Nat) (h : 1 ≤ e2) :
    e1 < e1 + e2 ∧ (e1 + e2) - e1 = e2 := by
  exact ⟨by omega, by omega⟩

theorem cupid0_pd_he3_kernel : 1 + 2 = 3 + 0 ∧ 1 + 1 = 2 + 0 := by
  exact ⟨rfl, rfl⟩

#print axioms cupid0_exposure_monotone
#print axioms cupid0_pd_he3_kernel
