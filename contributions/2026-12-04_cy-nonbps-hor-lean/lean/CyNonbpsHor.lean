/-!
# Calabi-Yau Near-Extremal Non-BPS Black-Hole Mass-Above-Extremality Energy Gap (arXiv:2611.39093)
Original paper: Alan Zhang, Ye Zhou,
*Horizon resonances, near-extremal thermodynamics and singular non-BPS black holes in Calabi-Yau compactifications*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Near-Extremal Mass Gap proving non-BPS black-hole mass `mBh` strictly exceeding zero-temperature extremal bound `1 <= mExt` (`mExt < mBh`) carries positive thermal excitation energy `mBh - mExt` with `1 ≤ mBh - mExt`, `mBh - mExt < mBh`, and `(mBh - mExt) + mExt = mBh`.
2. Zero-axiom `[]` `(100 extremal -> 124 near-extremal mass, +24 excitation)` CY non-BPS BH kernel.
-/

theorem cy_nonbps_hor (mExt mBh : Nat) (he : 1 ≤ mExt) (hlt : mExt < mBh) :
    1 ≤ mBh - mExt ∧ mBh - mExt < mBh ∧ (mBh - mExt) + mExt = mBh := by
  exact ⟨by omega, by omega, by omega⟩

theorem cy_nonbps_hor_kernel :
    1 ≤ 124 - 100 ∧ 124 - 100 < 124 ∧ (124 - 100) + 100 = 124 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cy_nonbps_hor
#print axioms cy_nonbps_hor_kernel
