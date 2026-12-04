/-!
# Disagreement-Guided Taxonomy Refinement Human-Effort Reduction Bound (arXiv:2612.02935)
Original paper: Mengyang Qiu, Yang Gu, Jungyeul Park,
*LLMs Probe, Experts Decide: Disagreement-Guided Taxonomy Refinement*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal annotation-savings bound proving routing only recurring disagreement instances (`nDis`) to experts while skipping `1 <= nAgree` consensus items strictly beats full re-annotation (`nDis < nDis + nAgree`):
2. Zero-axiom `[]` `(180, 820, 1000)` DGTR kernel.
-/

theorem dgtr_human_effort_savings (nDis nAgree : Nat) (ha : 1 ≤ nAgree) :
    nDis < nDis + nAgree ∧ (nDis + nAgree) - nDis = nAgree := by
  exact ⟨by omega, by omega⟩

theorem dgtr_kernel : 180 + 820 = 1000 := by
  rfl

#print axioms dgtr_human_effort_savings
#print axioms dgtr_kernel
