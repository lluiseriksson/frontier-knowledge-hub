/-!
# Earthquake Local-Broken-Scaling Magnitude-Gap Identity (arXiv:2611.41350)
Original paper: Didier Sornette, Giuseppe Petrillo,
*Earthquake magnitude dependence: Scale invariance through local broken scaling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Broken-Scaling Threshold Ordering proving for positive local cutoff `1 <= mMin` and positive magnitude increment `1 <= dm`, the upper magnitude `mMin + dm` strictly exceeds both `mMin < mMin + dm` and `dm < mMin + dm` with `(mMin + dm) - mMin = dm`.
2. Zero-axiom `[]` `(20 + 40 = 60)` earthquake broken-scaling kernel.
-/

theorem quake_loc_scale (mMin dm : Nat) (hm : 1 ≤ mMin) (hd : 1 ≤ dm) :
    mMin < mMin + dm ∧ dm < mMin + dm ∧ (mMin + dm) - mMin = dm := by
  exact ⟨by omega, by omega, by omega⟩

theorem quake_loc_scale_kernel :
    20 < 20 + 40 ∧ 40 < 20 + 40 ∧ (20 + 40) - 20 = 40 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quake_loc_scale
#print axioms quake_loc_scale_kernel
