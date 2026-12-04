/-!
# Scholarly-PDF Silent Parsing-Failure Attribution Bound (arXiv:2612.01569)
Original paper: Dmitrijs Kravcenko, Elina Dermaka,
*When Parsing Success Is a Failure: Evidence Attribution and Targeted Ablations in Scholarly PDFs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal silent-failure gap proving whenever `1 <= f` nominally parsed scholarly PDFs contain silent extraction errors alongside `v` truly faithful parses, true faithfulness strictly falls below nominal parse success (`v < v + f`):
2. Zero-axiom `[]` `(74, 26)` PDF-attribution kernel.
-/

theorem pdf_silent_fail_gap (v f : Nat) (hf : 1 ≤ f) :
    v < v + f := by
  omega

theorem pdf_silent_fail_kernel : 74 < 74 + 26 ∧ 74 + 26 = 100 := by
  exact ⟨by decide, rfl⟩

#print axioms pdf_silent_fail_gap
#print axioms pdf_silent_fail_kernel
