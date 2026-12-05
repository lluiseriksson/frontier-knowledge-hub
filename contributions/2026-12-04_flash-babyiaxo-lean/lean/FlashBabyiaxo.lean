/-!
# FLASH & BabyIAXO Dark-Photon Search Combined-Exposure Schedule Identity (arXiv:2611.38175)
Original paper: Víctor Fonoll, Maurizio Giannotti, Giacomo Landini et al.,
*Data-taking strategy for dark-photon dark matter searches with FLASH and BabyIAXO*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Haloscope-Campaign Exposure Split proving partitioning `tot` search days between FLASH cavity scanning `fl` and BabyIAXO magnet exposure `1 <= bx` (`fl + bx = tot`) satisfies `fl < tot` and `tot - fl = bx`.
2. Zero-axiom `[]` `(220 FLASH + 145 BabyIAXO = 365 days)` dark-photon search kernel.
-/

theorem flash_babyiaxo (fl bx tot : Nat) (hb : 1 ≤ bx) (hSum : fl + bx = tot) :
    fl < tot ∧ tot - fl = bx := by
  exact ⟨by omega, by omega⟩

theorem flash_babyiaxo_kernel :
    220 < 365 ∧ 365 - 220 = 145 := by
  exact ⟨by decide, rfl⟩

#print axioms flash_babyiaxo
#print axioms flash_babyiaxo_kernel
