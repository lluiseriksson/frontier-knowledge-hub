/-!
# BEVVoting Multi-View 3D Pedestrian Detection Majority-Quorum Criterion (arXiv:2612.01752)
Original paper: Rasho Ali, Max Mehltretter, Christian Heipke,
*BEVVoting: Multi-View Voting for Weakly Supervised 3D Pedestrian Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-view voting quorum equivalence proving positive BEV votes strictly beat negative votes (`vNo < vYes`) if and only if twice the positive votes exceed total camera views (`vYes + vNo < 2 * vYes`):
2. Zero-axiom `[]` `(5, 2)` BEVVoting kernel.
-/

theorem bevvoting_quorum_iff (vYes vNo : Nat) :
    vNo < vYes ↔ vYes + vNo < 2 * vYes := by
  constructor <;> intro h <;> omega

theorem bevvoting_kernel : 5 + 2 = 7 ∧ 7 < 2 * 5 := by
  exact ⟨rfl, by decide⟩

#print axioms bevvoting_quorum_iff
#print axioms bevvoting_kernel
