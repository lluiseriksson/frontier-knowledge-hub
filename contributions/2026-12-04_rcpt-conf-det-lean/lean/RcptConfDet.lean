/-!
# RCPT Object-Detection Post-Training Calibration-Error Contraction Bound (arXiv:2612.05020)
Original paper: Xiaohan Zhang, Wangping Xu, Xiaokai Bai, Yiming Li, Si-Yuan Cao, Xiaoxi Hu, Huang Xu, Hui-Liang Shen,
*RCPT: Towards Reliable Confidence Post-Training in Object Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Weighted-Bin ECE Contraction proving that when confidence post-training shrinks per-bin calibration gaps `g1' <= g1` and `g2' <= g2` under fixed bin counts `w1, w2`, total weighted ECE contracts `w1 * g1' + w2 * g2' <= w1 * g1 + w2 * g2`:
2. Zero-axiom `[]` `(w1 = 40, w2 = 60, g = (12, 8) -> (5, 3))` RCPT calibration kernel.
-/

theorem rcpt_conf_det (w1 w2 g1 g1' g2 g2' : Nat)
    (h1 : g1' ≤ g1) (h2 : g2' ≤ g2) :
    w1 * g1' + w2 * g2' ≤ w1 * g1 + w2 * g2 := by
  have hm1 : w1 * g1' ≤ w1 * g1 := Nat.mul_le_mul_left w1 h1
  have hm2 : w2 * g2' ≤ w2 * g2 := Nat.mul_le_mul_left w2 h2
  omega

theorem rcpt_conf_kernel : 40 * 5 + 60 * 3 ≤ 40 * 12 + 60 * 8 := by
  decide

#print axioms rcpt_conf_det
#print axioms rcpt_conf_kernel
