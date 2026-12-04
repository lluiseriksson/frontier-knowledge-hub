/-!
# The Agent Amendments Benchmark-Exam Repair Conservation (arXiv:2612.04609)
Original paper: Matthew Hull, Alex Greenhalgh, Jonathan Bodea, Aeree Cho, ShengYun Peng, Ali Payani, Duen Horng Chau,
*The Agent Amendments: Repairing exams for trustworthy evaluation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Exam-Integrity Conservation proving positive flawed benchmark items `nFlaw >= 1` under `nValid + nFlaw = nItems` enforce `nValid < nItems`:
2. Zero-axiom `[]` `(85, 15, 100)` Agent-Amendments kernel.
-/

theorem agent_exam_rep (nValid nFlaw nItems : Nat)
    (hPart : nValid + nFlaw = nItems) (hPos : 1 ≤ nFlaw) :
    nValid < nItems := by
  omega

theorem agent_exam_kernel : 85 + 15 = 100 ∧ 85 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms agent_exam_rep
#print axioms agent_exam_kernel
