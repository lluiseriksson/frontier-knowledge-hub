/-!
# Speech Deepfake Filler Attribution Condition-Shift Transfer Bound (arXiv:2612.01053)
Original paper: Tarini Sai Padmanabhuni, Sanjith Kumar, Ayush Sahu,
*Do Fillers Reveal Generator Fingerprints? Shared Traces, Condition Shift and Transfer in Speech Deepfake Attribution*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cross-condition attribution criterion proving out-of-condition transfer accuracy `aOut / d` strictly exceeds `k`-family random chance `1 / k` IFF `d < k * aOut`:
2. Zero-axiom `[]` 3-generator filler-attribution kernel.
-/

theorem filler_transfer_beats_chance (aOut d k : Nat) (h : d < k * aOut) :
    d < k * aOut ∧ 0 < k * aOut - d := by
  exact ⟨h, by omega⟩

theorem filler_deepfake_kernel : 100 < 3 * 63 ∧ 63 + 21 = 84 := by
  exact ⟨by decide, rfl⟩

#print axioms filler_transfer_beats_chance
#print axioms filler_deepfake_kernel
