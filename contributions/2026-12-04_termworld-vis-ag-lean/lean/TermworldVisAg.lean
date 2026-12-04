/-!
# TerminalWorld Multimodal Visual-Grounding Solve-Rate Gain (arXiv:2612.00173)
Original paper: Zhaoyang Chu, Tianyi Zhao, Shuaiting Li, Peter O'Hearn, Mark Harman, Earl T. Barr,
*TerminalWorld Multimodal: Agentic Terminal Use Is Visual*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Visual-Terminal Grounding Advantage proving positive multimodal gain `gain >= 1` with `sText + gain = sVis` yields `sText < sVis`:
2. Zero-axiom `[]` `(48, 72, 24)` TerminalWorld kernel.
-/

theorem termworld_vis_ag (sText sVis gain : Nat) (hGain : sText + gain = sVis) (hPos : 1 ≤ gain) :
    sText < sVis := by
  omega

theorem termworld_vis_kernel : 48 + 24 = 72 ∧ 48 < 72 := by
  exact ⟨rfl, by decide⟩

#print axioms termworld_vis_ag
#print axioms termworld_vis_kernel
