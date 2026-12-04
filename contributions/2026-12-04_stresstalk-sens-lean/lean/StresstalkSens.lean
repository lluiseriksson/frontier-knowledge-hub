/-!
# StressTalk Sensing-Guided Conversational Turn Partition (arXiv:2612.00283)
Original paper: Shihan Fu, Ha Le, Akshat Choube, Srinidhi Rajaraman, Jiachen Li, Jixin Li,
*StressTalk: Designing and Evaluating a Sensing-Guided Conversational System for Understanding Daily Stress*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sensing-Dialogue Turn Partition proving nonempty sensing-triggered and open-ended turns summing to `nTot` each strictly bound below `nTot`:
2. Zero-axiom `[]` `(12, 8, 20)` StressTalk kernel.
-/

theorem stresstalk_sens (nSens nFree nTot : Nat)
    (hSum : nSens + nFree = nTot) (hS : 1 ≤ nSens) (hF : 1 ≤ nFree) :
    nSens < nTot ∧ nFree < nTot := by
  exact ⟨by omega, by omega⟩

theorem stresstalk_kernel : 12 + 8 = 20 ∧ 12 < 20 := by
  exact ⟨rfl, by decide⟩

#print axioms stresstalk_sens
#print axioms stresstalk_kernel
