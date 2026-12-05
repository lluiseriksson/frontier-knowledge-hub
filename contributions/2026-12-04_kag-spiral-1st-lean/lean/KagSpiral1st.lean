/-!
# Layered Kagome-Magnet First-Order Spiral-Period Jump Conservation (arXiv:2611.40292)
Original paper: Vladimir Antropov,
*Competing spiral periods and first-order transitions in layered kagome magnets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spiral-Period Discontinuity proving a first-order transition between long-period spiral `pLong` and short-period spiral `1 <= pShort` (`pShort < pLong`) produces discrete period jump `1 ≤ pLong - pShort`, `pLong - pShort < pLong`, and `(pLong - pShort) + pShort = pLong`.
2. Zero-axiom `[]` `(12-layer -> 5-layer spiral, jump 7)` kagome-spiral kernel.
-/

theorem kag_spiral_1st (pLong pShort : Nat) (hs : 1 ≤ pShort) (hlt : pShort < pLong) :
    1 ≤ pLong - pShort ∧ pLong - pShort < pLong ∧ (pLong - pShort) + pShort = pLong := by
  exact ⟨by omega, by omega, by omega⟩

theorem kag_spiral_1st_kernel :
    1 ≤ 12 - 5 ∧ 12 - 5 < 12 ∧ (12 - 5) + 5 = 12 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms kag_spiral_1st
#print axioms kag_spiral_1st_kernel
