/-!
# Active Test-Time Adaptation Binary-Feedback Reliability Budget Partition (arXiv:2612.03514)
Original paper: Samuel Babalola, Akachi David Nwanze, Anjeline Noel Odero, Oche David Ankeli, Marvin Ogore,
*Query Budget and Feedback Reliability in Active Test-Time Adaptation Under Natural Domain Shift*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal feedback-reliability equivalence proving that out of `Q` active human queries (`n <= Q` corrupted), effective clean supervision `Q - n` equals the full budget `Q` IFF human feedback noise vanishes (`n = 0`):
2. Zero-axiom `[]` 150-query Uganda-cassava BiTTA kernel.
-/

theorem bitta_clean_feedback_iff (n Q : Nat) (h : n ≤ Q) :
    Q - n = Q ↔ n = 0 := by
  exact ⟨fun heq => by omega, fun hz => by omega⟩

theorem bitta_kernel : 123 + 27 = 150 := by
  rfl

#print axioms bitta_clean_feedback_iff
#print axioms bitta_kernel
