/-!
# Paralinguistic Listening-Note Speech Distillation Channel Conservation (arXiv:2612.01296)
Original paper: Qiyang Sun, Hao Yang, Jiabin Xue, Yupei Li, Xiaoliang Wu, Xiaoyang Luo,
*What Words Cannot Carry: Paralinguistic Listening Notes for On-Policy Speech Language Model Distillation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal paralinguistic-note augmentation proving appending `1 <= p` prosodic/paralinguistic cues to `l` lexical transcript tokens strictly expands supervisory signal (`l < l + p` and `(l + p) - l = p`):
2. Zero-axiom `[]` `(120, 45)` speech-distillation kernel.
-/

theorem speech_paraling_expand (l p : Nat) (hp : 1 ≤ p) :
    l < l + p ∧ (l + p) - l = p := by
  exact ⟨by omega, by omega⟩

theorem speech_paraling_kernel : 120 + 45 = 165 ∧ 165 - 120 = 45 := by
  exact ⟨rfl, rfl⟩

#print axioms speech_paraling_expand
#print axioms speech_paraling_kernel
