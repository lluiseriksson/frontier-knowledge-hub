/-!
# Pre-AI Health-Claim Advice-Revision Net-Advantage Balance (arXiv:2612.05758)
Original paper: Christoph Trattner, Tobias Jovial Wessel, Yelyzaveta Lysova, Alain Starke,
*Deciding before AI advice: Greater perceived ownership, no later advantage in health-claim verification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Advice-Switch Balance Equivalence proving after `gain` helpful revisions and `loss <= pre + gain` harmful revisions, post-advice accuracy equals pre-advice accuracy (`pre + gain - loss = pre`) if and only if `gain = loss`:
2. Zero-axiom `[]` `(70 + 8 - 8 = 70)` health-claim kernel.
-/

theorem pre_ai_health (pre gain loss : Nat) (hLe : loss ≤ pre + gain) :
    (pre + gain - loss = pre) ↔ (gain = loss) := by
  constructor <;> intro h <;> omega

theorem pre_ai_health_kernel : 70 + 8 - 8 = 70 ∧ 65 + 12 - 12 = 65 := by
  exact ⟨rfl, rfl⟩

#print axioms pre_ai_health
#print axioms pre_ai_health_kernel
