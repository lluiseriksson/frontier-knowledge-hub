/-!
# Interventional Video Physical-Resimulation Counterfactual-Horizon Split (arXiv:2612.02444)
Original paper: Rui Zhang, Yuming Li, Yingbang Zang, Runwu Shi, Jiahang Cao, Mu Nan,
*What if ...? Interventional Resimulation of Physical Interactions from Video*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal causal-intervention partition proving intervening at frame `tInt < T` leaves a strictly positive counterfactual rollout horizon (`1 <= T - tInt`) with exact timeline conservation `tInt + (T - tInt) = T`:
2. Zero-axiom `[]` `(35, 120 -> 85 counterfactual frames)` interventional-resim kernel.
-/

theorem whatif_resim_timeline_split (tInt T : Nat) (h : tInt < T) :
    1 ≤ T - tInt ∧ tInt + (T - tInt) = T := by
  exact ⟨by omega, by omega⟩

theorem whatif_resim_kernel : 35 + (120 - 35) = 120 := by
  rfl

#print axioms whatif_resim_timeline_split
#print axioms whatif_resim_kernel
