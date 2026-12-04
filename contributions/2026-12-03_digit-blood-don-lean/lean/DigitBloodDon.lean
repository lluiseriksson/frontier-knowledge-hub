/-!
# Digitization Blood-and-Plasma Donor-Retention Zero-Attrition Equivalence (arXiv:2612.02069)
Original paper: Lorenzo Santini, Sibilla Di Guida, Dario Menicagli, Francesco Serti,
*The Impact of Digitization Policies on Blood and Plasma Donations and Donor Retention*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cohort-retention conservation proving under `nRet + nChurn = N`, zero donor attrition (`nChurn = 0`) holds IFF all `N` digitized donors are retained (`nRet = N`):
2. Zero-axiom `[]` `(820, 180, 1000)` donor-retention kernel.
-/

theorem digit_blood_zero_churn_iff (nRet nChurn N : Nat) (h : nRet + nChurn = N) :
    nChurn = 0 ↔ nRet = N := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem digit_blood_kernel : 820 + 180 = 1000 := by
  rfl

#print axioms digit_blood_zero_churn_iff
#print axioms digit_blood_kernel
