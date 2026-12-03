/-!
# `SuriTrain` Suricata Rule Engineering: False-Positive Pruning Precision Gain (arXiv:2612.03796)
Original paper: Koen T. W. Teuwen, Tom Mulders, Emmanuele Zambon, and Luca Allodi,
*SuriTrain: A Platform to Train Network Intrusion Detection Rule Engineers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SOC rule-refinement precision-gain theorem (`Prec = TP / (TP + FP)`):
   for preserved true detections `TP > 0` and pruned false positives `FP2 < FP1`, proves
   cleared-denominator strict precision rise `TP * (TP + FP2) < TP * (TP + FP1)` AND `TP <= TP + FP2`!
2. Zero-axiom `[]` `(TP = 40: pruning FP 60 -> 10 lifts precision from 40% to 80%)` kernel.
-/

theorem suritrain_fp_pruning_precision_universal (TP FP1 FP2 : Nat)
    (hTP : 0 < TP) (hprune : FP2 < FP1) :
    TP * (TP + FP2) < TP * (TP + FP1) ∧ TP ≤ TP + FP2 :=
  ⟨Nat.mul_lt_mul_of_pos_left (by omega) hTP, by omega⟩

theorem suritrain_rule_prec_kernel :
    (40 * (40 + 10) < 40 * (40 + 60)) ∧ (40 * 5 = 4 * (40 + 10)) :=
  ⟨by decide, rfl⟩

#print axioms suritrain_fp_pruning_precision_universal
#print axioms suritrain_rule_prec_kernel
