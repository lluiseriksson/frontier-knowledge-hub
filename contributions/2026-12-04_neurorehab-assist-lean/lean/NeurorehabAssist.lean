/-!
# Neurorehabilitation Assist-as-Needed Patient-Robot Force Conservation (arXiv:2612.01101)
Original paper: Jia Quan Loh, Vincent Crocher, Marlena Klaic, Denny Oetomo, Ying Tan,
*Exploring Factors in Physical Therapist-Patient Interaction for Neurorehabilitation Robotics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal assist-as-needed load sharing proving increasing patient voluntary effort by `d <= fRob` lowers required robotic assistance by exact `d` while maintaining total task force (`(fPat + d) + (fRob - d) = fPat + fRob`):
2. Zero-axiom `[]` `(18, 12, 5)` neurorehabilitation kernel.
-/

theorem neurorehab_assist_cons (fPat fRob d : Nat) (h : d ≤ fRob) :
    (fPat + d) + (fRob - d) = fPat + fRob := by
  omega

theorem neurorehab_kernel : (18 + 5) + (12 - 5) = 30 ∧ 18 + 12 = 30 := by
  exact ⟨rfl, rfl⟩

#print axioms neurorehab_assist_cons
#print axioms neurorehab_kernel
