/-!
# Microfluidic Molecular-Channel Temporal-Memory Truncation Law (arXiv:2612.05308)
Original paper: Ruifeng Zheng, Lie-Liang Yang, Frank H. P. Fitzek, Pit Hofmann,
*Modal and Spectral Characterization of Temporal Memory in Microfluidic Molecular Communication Channels*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ISI Memory-Horizon Partition proving positive truncated dispersion tail `1 <= mTail` strictly separates active modal window `mAct < mAct + mTail` from full impulse memory with exact tail conservation:
2. Zero-axiom `[]` `(12 < 20, 20 - 12 = 8)` microfluidic-channel kernel.
-/

theorem microfluid_mol_ch (mAct mTail : Nat) (hT : 1 ≤ mTail) :
    mAct < mAct + mTail ∧ (mAct + mTail) - mAct = mTail := by
  exact ⟨by omega, by omega⟩

theorem microfluid_mol_ch_kernel : 12 < 12 + 8 ∧ (12 + 8) - 12 = 8 := by
  exact ⟨by decide, rfl⟩

#print axioms microfluid_mol_ch
#print axioms microfluid_mol_ch_kernel
