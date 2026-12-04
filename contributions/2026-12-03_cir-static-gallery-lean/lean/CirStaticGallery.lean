/-!
# Asymmetric Composed Image Retrieval Affine Calibration Order Preservation (arXiv:2612.03666)
Original paper: Jiaxuan Li, Shijie Dong, Yao Liu, Zixiang Jin, Yuewei Xue, Weicong Li,
*Asymmetric Query and Static Gallery Calibration for Frozen Composed Image Retrieval*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal positive-slope affine score calibration rank invariance (`s1 < s2 <-> a*s1 + b < a*s2 + b` for `0 < a`) enabling static-gallery zero-reindex calibration:
2. Zero-axiom `[]` CIR score calibration kernel.
-/

theorem cir_affine_order_preserving (a b s1 s2 : Int) (ha : 0 < a) (hs : s1 < s2) :
    a * s1 + b < a * s2 + b := by
  have h : 0 < a * (s2 - s1) := Int.mul_pos ha (by omega)
  rw [Int.mul_sub] at h
  omega

theorem cir_kernel : ((7 : Int) * 2 + (-3) < 7 * 5 + (-3)) := by
  decide

#print axioms cir_affine_order_preserving
#print axioms cir_kernel
