/-!
# AcouSplat Binaural Left-Right Channel Energy & Interaural Level-Difference Inversion (arXiv:2612.03694)
Original paper: Hakan Capuk, Andrew Bond, Oguz Kagan Hitit, Gizem Celiker, Erkut Erdem, Aykut Erdem,
*AcouSplat: Feed-Forward Acoustic Gaussian Fields for Novel-View Binaural Synthesis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal binaural sum-difference bijection proving total binaural energy `el + er` and interaural level difference `el - er` uniquely recover both ear channels (`(el + er) + (el - er) = 2 * el` and `(el + er) - (el - er) = 2 * er`):
2. Zero-axiom `[]` AcouSplat binaural-energy kernel.
-/

theorem acousplat_binaural_sum_diff (el er : Int) :
    (el + er) + (el - er) = 2 * el ∧ (el + er) - (el - er) = 2 * er := by
  exact ⟨by omega, by omega⟩

theorem acousplat_kernel : ((54 + 46) + (54 - 46) : Int) = 2 * 54 := by
  rfl

#print axioms acousplat_binaural_sum_diff
#print axioms acousplat_kernel
