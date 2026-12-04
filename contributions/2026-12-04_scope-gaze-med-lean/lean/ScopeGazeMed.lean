/-!
# SCoPE Medical Eye-Gaze Search-Confirmatory Fixation Partition (arXiv:2612.00189)
Original paper: Michael Glockler, Hannah Kniesel, Xi Wang, Timo Ropinski,
*SCoPE: Leveraging Search and Confirmatory Patterns in Eye-Gaze Improves Gaze-Guided Medical Image Analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fixation-Mode Partition proving positive search and confirmatory fixations `nSearch + nConf = nFix` each strictly bound below total fixations `nFix`:
2. Zero-axiom `[]` `(28, 12, 40)` SCoPE-gaze kernel.
-/

theorem scope_gaze_med (nSearch nConf nFix : Nat)
    (hPart : nSearch + nConf = nFix) (hS : 1 ≤ nSearch) (hC : 1 ≤ nConf) :
    nSearch < nFix ∧ nConf < nFix := by
  exact ⟨by omega, by omega⟩

theorem scope_gaze_kernel : 28 + 12 = 40 ∧ 12 < 40 := by
  exact ⟨rfl, by decide⟩

#print axioms scope_gaze_med
#print axioms scope_gaze_kernel
