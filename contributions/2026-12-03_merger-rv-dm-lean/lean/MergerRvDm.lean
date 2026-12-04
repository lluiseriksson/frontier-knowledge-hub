/-!
# Galaxy-Merger Mass Conservation & Minor-Merger Mass-Ratio Equivalence (arXiv:2612.02341)
Original paper: Hai Zhu, Juntai Shen,
*The merger mass ratio shapes the local radial velocity distributions of accreted stars and dark matter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal merger-ratio criterion proving under total halo mass conservation `mHost + mSat = mTot`, the accreted satellite is strictly less massive than the host (`mSat < mHost`) IFF it carries less than half the merged mass (`2 * mSat < mTot`):
2. Zero-axiom `[]` `1:4` merger (`800 + 200 = 1000`) kernel.
-/

theorem merger_minor_ratio_iff (mHost mSat mTot : Nat) (h : mHost + mSat = mTot) :
    mSat < mHost ↔ 2 * mSat < mTot := by
  exact ⟨fun hlt => by omega, fun h2 => by omega⟩

theorem merger_rv_kernel : 800 + 200 = 1000 ∧ 2 * 200 < 1000 := by
  exact ⟨rfl, by decide⟩

#print axioms merger_minor_ratio_iff
#print axioms merger_rv_kernel
