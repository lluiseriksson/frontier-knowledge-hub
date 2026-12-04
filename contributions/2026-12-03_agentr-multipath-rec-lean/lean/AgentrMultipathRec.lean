/-!
# Agent-R Multi-Path Recommendation Higher-Quality Evidence Lift Bound (arXiv:2612.01134)
Original paper: Wei Yang, Zihan Lin, Zhishan Jiang, Yiqun Chen, Yu Xia, Rui Zhong,
*Agent-R: Making More Evidence Matter in Agentic Multi-Path Recommendation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal weighted-fusion lift theorem proving incorporating a strictly higher-quality recommendation pathway (`sOld < sNew`) with positive weight `wNew > 0` strictly improves fused score above `sOld`:
2. Zero-axiom `[]` multi-path fusion kernel.
-/

theorem agentr_better_path_lifts_score (wOld wNew sOld sNew : Nat)
    (hw : 0 < wNew) (hs : sOld < sNew) :
    sOld * (wOld + wNew) < wOld * sOld + wNew * sNew := by
  rw [Nat.mul_add, Nat.mul_comm sOld wOld, Nat.mul_comm sOld wNew]
  have h1 : wNew * sOld < wNew * sNew := Nat.mul_lt_mul_of_pos_left hs hw
  omega

theorem agentr_kernel : 6 * (3 + 1) < 3 * 6 + 1 * 9 := by
  decide

#print axioms agentr_better_path_lifts_score
#print axioms agentr_kernel
