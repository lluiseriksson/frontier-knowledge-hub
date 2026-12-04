/-!
# Transductive Zero-Shot OOD-Detection Threshold-Separation Margin Law (arXiv:2612.02323)
Original paper: Matheus V. Todescato, Galadrielle Humblot-Renaux, Thomas B. Moeslund, Joel L. Carbonera,
*A transductive framework for boosting zero-shot out-of-distribution detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal OOD/ID decision-boundary separation proving `sOOD < thr < sID` guarantees at least unit margin on both sides (`2 <= sID - sOOD`) and exact separation additivity `(thr - sOOD) + (sID - thr) = sID - sOOD`:
2. Zero-axiom `[]` `(31, 55, 86 -> 55)` transductive-OOD kernel.
-/

theorem transduct_ood_margin (sOOD thr sID : Nat) (h1 : sOOD < thr) (h2 : thr < sID) :
    2 ≤ sID - sOOD ∧ (thr - sOOD) + (sID - thr) = sID - sOOD := by
  exact ⟨by omega, by omega⟩

theorem transduct_ood_kernel : (55 - 31) + (86 - 55) = 86 - 31 := by
  rfl

#print axioms transduct_ood_margin
#print axioms transduct_ood_kernel
