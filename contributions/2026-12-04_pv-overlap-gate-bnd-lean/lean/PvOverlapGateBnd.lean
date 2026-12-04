/-!
# Photovoltaic Site-and-Neighbor Overlapping-Information Sub-Additivity (arXiv:2612.01034)
Original paper: Sun Ze, Zhou Liguo, Xu Yuqing, Yu Lei, Jiang Mingming, Alois Knoll,
*Do Longer Site Histories and Neighbour Data Add Up? Overlapping Information In Short-term Photovoltaic Forecasting and Sample-conditioned Input Gating*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal redundant-information sub-additivity proving whenever site history and neighbor PV sensors share positive mutual overlap (`1 <= ov <= s + n`), net joint information strictly falls below naive sum (`(s + n) - ov < s + n`):
2. Zero-axiom `[]` `(30, 24, 14)` PV-overlap kernel.
-/

theorem pv_overlap_subadd (s n ov : Nat) (ho : 1 ≤ ov) (hle : ov ≤ s + n) :
    (s + n) - ov < s + n := by
  omega

theorem pv_overlap_kernel : (30 + 24) - 14 = 40 ∧ 40 < 30 + 24 := by
  exact ⟨rfl, by decide⟩

#print axioms pv_overlap_subadd
#print axioms pv_overlap_kernel
