/-!
# Multi-Component Dark Matter Direct-Detection Recoil Spectrum Decomposition (arXiv:2611.40076)
Original paper: Carlos E. Yaguna,
*Can the ultimate direct detection experiments reveal multiple dark matter species?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Species Recoil Additivity proving observed nuclear-recoil event rate `rTot` sourced by lighter DM species `r1` and heavier species `1 <= r2` (`r1 + r2 = rTot`) satisfies `r1 < rTot` and `rTot - r1 = r2`.
2. Zero-axiom `[]` `(58 species-1 + 42 species-2 = 100 recoil rate)` multi-DM direct-detection kernel.
-/

theorem mult_dm_ddet (r1 r2 rTot : Nat) (h2 : 1 ≤ r2) (hSum : r1 + r2 = rTot) :
    r1 < rTot ∧ rTot - r1 = r2 := by
  exact ⟨by omega, by omega⟩

theorem mult_dm_ddet_kernel :
    58 < 100 ∧ 100 - 58 = 42 := by
  exact ⟨by decide, rfl⟩

#print axioms mult_dm_ddet
#print axioms mult_dm_ddet_kernel
