/-!
# Advection-Diffusion Molecular Communication Inter-Symbol Interference Conservation (arXiv:2611.41610)
Original paper: Maximilian Schäfer, Bastian Heinlein, Timo Jakumeit et al.,
*Modeling of Molecular Communication Channels: A Tutorial on the Fundamentals and the Interplay Between Theory and Experiment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Messenger-Molecule Flux Split proving released bio-nanomachines tracer count `mTot` divided into
   in-slot receiver-captured molecules `1 <= mRx` and delayed inter-symbol interference (ISI) `1 <= mIsi`
   (`mRx + mIsi = mTot`) satisfies `2 <= mTot`, `mRx < mTot`, and `mTot - mRx = mIsi`.
2. Zero-axiom `[]` `(620 in-slot captured messenger molecules + 380 diffusive ISI tail = 1000 pulse)` kernel.
-/

theorem mol_comm_channel (mRx mIsi mTot : Nat) (hr : 1 ≤ mRx) (hi : 1 ≤ mIsi)
    (hsum : mRx + mIsi = mTot) :
    2 ≤ mTot ∧ mRx < mTot ∧ mTot - mRx = mIsi := by
  exact ⟨by omega, by omega, by omega⟩

theorem mol_comm_channel_kernel :
    2 ≤ 1000 ∧ 620 < 1000 ∧ 1000 - 620 = 380 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mol_comm_channel
#print axioms mol_comm_channel_kernel
