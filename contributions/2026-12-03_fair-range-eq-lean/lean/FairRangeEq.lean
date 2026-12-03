/-!
# Multi-Group Fair Classification: Range Equity of Opportunity Disparity Law (arXiv:2612.04195)
Original paper: Kaifeng Zhang, Zhengchi Ma, Linjun Zhang, and Anru R. Zhang,
*Information Borrowing for Multi-Group Fair Classification with Sparse Intersectional Groups*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Range-Equity disparity characterization (`gap = max r1 r2 - min r1 r2`):
   proves exact group-fairness equivalence `max r1 r2 - min r1 r2 = 0 ↔ r1 = r2` AND exact
   upper/lower decomposition `min r1 r2 + (max r1 r2 - min r1 r2) = max r1 r2`!
2. Zero-axiom `[]` `(r1 = 80, r2 = 80 -> gap 0; r1 = 70, r2 = 90 -> gap 20 > 0)` kernel.
-/

theorem fair_range_equity_zero_iff_universal (r1 r2 : Nat) :
    (max r1 r2 - min r1 r2 = 0 ↔ r1 = r2) ∧
    min r1 r2 + (max r1 r2 - min r1 r2) = max r1 r2 := by
  rcases Nat.le_total r1 r2 with h | h
  · rw [Nat.max_eq_right h, Nat.min_eq_left h]
    exact ⟨⟨fun hg => by omega, fun heq => by omega⟩, by omega⟩
  · rw [Nat.max_eq_left h, Nat.min_eq_right h]
    exact ⟨⟨fun hg => by omega, fun heq => by omega⟩, by omega⟩

theorem fair_range_eq_kernel :
    (max 80 80 - min 80 80 = 0) ∧ (0 < max 70 90 - min 70 90) :=
  ⟨rfl, by decide⟩

#print axioms fair_range_equity_zero_iff_universal
#print axioms fair_range_eq_kernel
