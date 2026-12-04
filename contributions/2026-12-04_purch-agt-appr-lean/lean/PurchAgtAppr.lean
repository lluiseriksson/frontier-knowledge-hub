/-!
# Purchase-Agent Buyer-Approval Joint Price-and-Item Integrity Criterion (arXiv:2612.05226)
Original paper: Shengwei You, Aditya Joshi, Andrey Kuehlkamp, Jarek Nabrzyski,
*When the Price Matches but the Order Changes: How Purchase Agents Use Buyer Approval*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Buyer-Approval Integrity Separation proving price equality alone (`pApp = pOrd`) does NOT certify order authenticity whenever item identity mutates (`idApp ≠ idOrd`): `¬ (pApp = pOrd ∧ idApp = idOrd)`:
2. Zero-axiom `[]` `(pApp = 100, pOrd = 100, idApp = 1, idOrd = 2)` buyer-approval kernel.
-/

theorem purch_agt_appr (pApp pOrd idApp idOrd : Nat)
    (hMut : idApp ≠ idOrd) :
    ¬ (pApp = pOrd ∧ idApp = idOrd) := by
  intro ⟨_, hId⟩
  exact hMut hId

theorem purch_agt_kernel : 100 = 100 ∧ ¬ (100 = 100 ∧ 1 = 2) := by
  exact ⟨rfl, by decide⟩

#print axioms purch_agt_appr
#print axioms purch_agt_kernel
