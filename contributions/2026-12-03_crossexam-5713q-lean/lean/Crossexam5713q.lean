/-!
# CrossExam Paired-Image Quadruple Judge-Evaluation Multiplication Identity (arXiv:2612.03224)
Original paper: Shuyang Hou, Xuan Qi, Ting Ye, Simon Shaolei Du,
*Seen but Overruled: Why Multimodal LLM Judges Miss Visual Errors and What Repairs Them*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2x2 cross-examination scaling identity proving crossing 2 paired images with 2 paired responses per quadruple across `Q` quadruples produces exact `4 * Q` controlled judgments (`Q + Q + Q + Q = 4 * Q`):
2. Zero-axiom `[]` 5,713-quadruple (`22,852` judgments) CrossExam kernel.
-/

theorem crossexam_quadruple_count (Q : Nat) :
    Q + Q + Q + Q = 4 * Q := by
  omega

theorem crossexam_5713_kernel : 4 * 5713 = 22852 := by
  rfl

#print axioms crossexam_quadruple_count
#print axioms crossexam_5713_kernel
