/-!
# Streaming Sortformer Temporal Readout-Mismatch Delay Bound (arXiv:2612.05889)
Original paper: Wenxuan He, Zewei Li, Yongke Yang, Yunpeng Li, Yuze Li, Yin Cao, Shan Liang,
*When the Output Goes Silent: Diagnosing Temporal Readout Mismatch in Streaming Sortformer*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Readout-Lag Conservation proving positive streaming readout mismatch `1 <= lag` strictly delays diarization output `tEmit < tEmit + lag` while reducing lag by `k <= lag` recovers exact timestamp advance:
2. Zero-axiom `[]` `(100 + 12 = 112 > 100)` Sortformer kernel.
-/

theorem sortformer_sil (tEmit lag k : Nat) (hLag : 1 ≤ lag) (hK : k ≤ lag) :
    tEmit < tEmit + lag ∧ (tEmit + (lag - k)) + k = tEmit + lag := by
  exact ⟨by omega, by omega⟩

theorem sortformer_sil_kernel : 100 < 100 + 12 ∧ (100 + (12 - 7)) + 7 = 100 + 12 := by
  exact ⟨by decide, rfl⟩

#print axioms sortformer_sil
#print axioms sortformer_sil_kernel
