/-!
# `Quantum-Enhanced RainNet` Heavy-Rainfall Nowcasting: False-Alarm Precision Law (arXiv:2612.00839)
Original paper: Zhaowei Li, Yixiong Chen, Yin Tao, Tianqi Zong, Jianjian Gao, and Jiaqi Chen,
*Quantum-Enhanced RainNet: A Hybrid Quantum-Classical Framework for Pixel-Level Segmentation of Hourly Heavy-Rainfall Events*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pixel-segmentation precision-gain theorem (`P = TP / (TP + FP)`, `TP > 0`, `FP1 < FP2`):
   proves cleared-denominator strict precision increase `TP * (TP + FP1) < TP * (TP + FP2)`
   (equivalently `TP / (TP + FP2) < TP / (TP + FP1)` when cutting heavy-rain false alarms)!
2. Zero-axiom `[]` `(TP = 40: FP = 10 -> 80% precision > 40% at FP = 60)` kernel.
-/

theorem rainnet_false_alarm_precision_universal (TP FP1 FP2 : Nat)
    (hTP : 0 < TP) (hfp : FP1 < FP2) :
    TP * (TP + FP1) < TP * (TP + FP2) :=
  Nat.mul_lt_mul_of_pos_left (by omega) hTP

theorem rainnet_prec_kernel :
    (40 * (40 + 10) < 40 * (40 + 60)) ∧ (40 * (40 + 0) < 40 * (40 + 20)) :=
  ⟨by decide, by decide⟩

#print axioms rainnet_false_alarm_precision_universal
#print axioms rainnet_prec_kernel
