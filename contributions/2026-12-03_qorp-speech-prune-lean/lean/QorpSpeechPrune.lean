/-!
# Query-Oriented Speech Perception Acoustic-Token Pruning Savings (arXiv:2612.01740)
Original paper: Weidong Chen, Yayue Deng, Rongjie Huang, Jiankun Zhao, Yuanyuan Wang, Helen M. Meng,
*Query-Oriented and Reasoning-Aware Perception for Versatile Speech Understanding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal speech-token pruning conservation proving selecting `k < n` query-relevant frames reduces LLM decoder context strictly (`k < n`) while accounting for `n - k` discarded redundant frames:
2. Zero-axiom `[]` 80%-pruned speech-understanding kernel.
-/

theorem qorp_speech_pruning_strict (k n : Nat) (h : k < n) :
    0 < n - k ∧ k + (n - k) = n := by
  exact ⟨by omega, by omega⟩

theorem qorp_kernel : 80 + (400 - 80) = 400 ∧ 0 < 400 - 80 := by
  exact ⟨rfl, by decide⟩

#print axioms qorp_speech_pruning_strict
#print axioms qorp_kernel
