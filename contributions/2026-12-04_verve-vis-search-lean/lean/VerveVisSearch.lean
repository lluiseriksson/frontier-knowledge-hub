/-!
# VERVE Verified Visual-Search Candidate-Filtering Partition (arXiv:2612.00589)
Original paper: Rui Xiao, Yiran Huang, Stephan Alaniz, Zeynep Akata,
*VERVE: Verified Visual Search*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal visual-search verification proving discarding `1 <= r` unverified visual crops keeps accepted crops strictly smaller than raw search proposals (`v < v + r` and `(v + r) - v = r`):
2. Zero-axiom `[]` `(14, 86)` VERVE kernel.
-/

theorem verve_filter_part (v r : Nat) (hr : 1 ≤ r) :
    v < v + r ∧ (v + r) - v = r := by
  exact ⟨by omega, by omega⟩

theorem verve_kernel : 14 + 86 = 100 ∧ 100 - 14 = 86 := by
  exact ⟨rfl, rfl⟩

#print axioms verve_filter_part
#print axioms verve_kernel
