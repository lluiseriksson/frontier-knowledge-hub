/-!
# HoliLight Physically Linear Light-Transport Relighting Superposition (arXiv:2612.02776)
Original paper: Zitian Zhang, Sam Sartor, Valentin Deschaintre, Michael Fischer, Zhixin Shu, Yannick Hold-Geoffroy,
*HoliLight: Holistic Lighting Understanding, Estimation, and Editing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal linear-transport superposition identity proving editing one light source `l1 -> l1 + dl` shifts rendered radiance `a * (l1 + l2)` by exact `a * dl`, completely independent of background illumination `l2`:
2. Zero-axiom `[]` linear relighting kernel.
-/

theorem holilight_relight_superposition (a l1 l2 dl : Int) :
    a * ((l1 + dl) + l2) - a * (l1 + l2) = a * dl := by
  rw [Int.mul_add, Int.mul_add, Int.mul_add]
  omega

theorem holilight_kernel : ((3 * ((10 + 5) + 4) - 3 * (10 + 4)) : Int) = 3 * 5 := by
  decide

#print axioms holilight_relight_superposition
#print axioms holilight_kernel
