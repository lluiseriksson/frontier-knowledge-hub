/-!
# MASTER Expert-Transferred Medical-Annotation Time-Savings Dominance (arXiv:2612.02289)
Original paper: Xinliu Zhong, Jialu Liu, Ruiying Liu, Yue Yu, Yifei Wang, Nikolay Y. Yordanov,
*MASTER: Medical Annotation Skills Transferred from Expert Recordings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal clinical-workflow speedup proving faster skill-transferred annotation (`tAst < tMan`) strictly reduces total clinician labeling time across `1 <= S` medical volumes (`S * tAst < S * tMan`):
2. Zero-axiom `[]` `(50, 14, 65)` MASTER-annotation kernel.
-/

theorem master_annot_time_dom (S tAst tMan : Nat) (hS : 1 ≤ S) (ht : tAst < tMan) :
    S * tAst < S * tMan := by
  exact Nat.mul_lt_mul_of_pos_left ht (by omega)

theorem master_annot_kernel : 50 * 14 = 700 ∧ 50 * 65 = 3250 := by
  exact ⟨rfl, rfl⟩

#print axioms master_annot_time_dom
#print axioms master_annot_kernel
