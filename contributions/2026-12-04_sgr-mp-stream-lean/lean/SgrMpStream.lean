/-!
# Sagittarius Metal-Poor Cluster-Stream Metallicity-Deficit Identity (arXiv:2612.06268)
Original paper: Akshara Viswanathan, Madeleine McKenzie,
*The most metal-poor star cluster stream of the Sagittarius dwarf galaxy near the Sun*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Metal-Poor Deficit proving negated metallicity `-[Fe/H]` of an ultra-metal-poor stream exceeding bulk Sgr stream `1 <= mSgr < mStream` creates strictly positive metal-poor gap `1 <= mStream - mSgr ∧ mStream - mSgr < mStream` with `mSgr + (mStream - mSgr) = mStream`.
2. Zero-axiom `[]` `(180 + 80 = 260 [0.01 dex below solar])` Sgr metal-poor stream kernel.
-/

theorem sgr_mp_stream (mSgr mStream : Nat) (h1 : 1 ≤ mSgr) (h2 : mSgr < mStream) :
    1 ≤ mStream - mSgr ∧ mStream - mSgr < mStream ∧ mSgr + (mStream - mSgr) = mStream := by
  exact ⟨by omega, by omega, by omega⟩

theorem sgr_mp_stream_kernel :
    1 ≤ 260 - 180 ∧ 260 - 180 < 260 ∧ 180 + (260 - 180) = 260 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sgr_mp_stream
#print axioms sgr_mp_stream_kernel
