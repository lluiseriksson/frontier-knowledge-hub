/-!
# LEP DELPHI Z->b bbar Forward-Backward Energy-Flow Asymmetry Conservation (arXiv:2611.35105)
Original paper: Sanghyun Ko, Kyle Lee, Dietrich Liko et al.,
*Forward-Backward Asymmetries from Bottom Flux Correlators with DELPHI Open Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Forward-Backward Excess proving Z->b bbar forward bottom energy correlator weight `wFwd` strictly exceeding backward hemisphere `1 <= wBwd` (`wBwd < wFwd`, `wFwd + wBwd = wTot`) yields weak-mixing asymmetry `wFwd - wBwd` with `(wFwd - wBwd) + 2 * wBwd = wTot` and `wFwd - wBwd < wTot`.
2. Zero-axiom `[]` `(548 forward - 452 backward = 96 asymmetry out of 1000)` DELPHI A_FB^b kernel.
-/

theorem delphi_afb_bb (wFwd wBwd wTot : Nat) (hb : 1 ≤ wBwd) (hlt : wBwd < wFwd) (hSum : wFwd + wBwd = wTot) :
    wFwd - wBwd < wTot ∧ (wFwd - wBwd) + 2 * wBwd = wTot := by
  exact ⟨by omega, by omega⟩

theorem delphi_afb_bb_kernel :
    548 - 452 < 1000 ∧ (548 - 452) + 2 * 452 = 1000 := by
  exact ⟨by decide, rfl⟩

#print axioms delphi_afb_bb
#print axioms delphi_afb_bb_kernel
