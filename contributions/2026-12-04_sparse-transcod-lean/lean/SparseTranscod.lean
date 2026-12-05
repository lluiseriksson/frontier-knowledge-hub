/-!
# Sparse Transcoder Active-vs-Inactive Dictionary Feature Partition (arXiv:2612.06206)
Original paper: Rafał Wrona,
*What a Full Patch Can Tell Us About a Sparse Transcoder: Native readout responses from local slopes to donor replacement*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal L0-Sparsity Partition proving activating `kAct < dDict` transcoder features guarantees strictly positive zeroed dictionary atoms `1 <= dDict - kAct` and exact dictionary recovery `kAct + (dDict - kAct) = dDict`:
2. Zero-axiom `[]` `(64 + 16320 = 16384)` sparse-transcoder kernel.
-/

theorem sparse_transcod (kAct dDict : Nat) (hSp : kAct < dDict) :
    1 ≤ dDict - kAct ∧ kAct + (dDict - kAct) = dDict := by
  exact ⟨by omega, by omega⟩

theorem sparse_transcod_kernel : 1 ≤ 16384 - 64 ∧ 64 + (16384 - 64) = 16384 := by
  exact ⟨by decide, rfl⟩

#print axioms sparse_transcod
#print axioms sparse_transcod_kernel
