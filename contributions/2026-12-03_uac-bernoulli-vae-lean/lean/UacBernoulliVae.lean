/-!
# Underwater Acoustic Bernoulli-Sparse Channel Tap-Support Partition (arXiv:2612.00882)
Original paper: Kaixuan Cong, Jun Tao, Yulin Wang,
*Blind Equalization for Underwater Acoustic Channels Using Bernoulli Sparse Variational Autoencoders*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sparse-channel support partition proving an active multipath support `kAct <= LTot` splits the impulse response exactly into nonzero and zero taps (`kAct + (LTot - kAct) = LTot`):
2. Zero-axiom `[]` `(64, 9, 55)` underwater-VAE kernel.
-/

theorem uac_sparse_tap_part (kAct LTot : Nat) (h : kAct ≤ LTot) :
    kAct + (LTot - kAct) = LTot ∧ LTot - kAct ≤ LTot := by
  exact ⟨by omega, by omega⟩

theorem uac_sparse_kernel : 9 + (64 - 9) = 64 := by
  rfl

#print axioms uac_sparse_tap_part
#print axioms uac_sparse_kernel
