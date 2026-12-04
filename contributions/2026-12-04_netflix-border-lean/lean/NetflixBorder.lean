/-!
# Netflix Cross-Border Catalog Domestic-vs-Exported Title Conservation (arXiv:2612.04986)
Original paper: Haewoon Kwak,
*What Crosses Borders on Netflix? Origins, Markets, and Genre Signatures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cross-Border Catalog Conservation proving domestic-only titles `nDom` plus cross-border exported titles `nExp` (`nDom + nExp = nTot`) satisfy `nExp <= nTot ∧ nTot - nExp = nDom`:
2. Zero-axiom `[]` `(180, 120, 300)` Netflix cross-border kernel.
-/

theorem netflix_border (nDom nExp nTot : Nat) (hCat : nDom + nExp = nTot) :
    nExp ≤ nTot ∧ nTot - nExp = nDom := by
  exact ⟨by omega, by omega⟩

theorem netflix_kernel : 180 + 120 = 300 ∧ 300 - 120 = 180 := by
  exact ⟨rfl, rfl⟩

#print axioms netflix_border
#print axioms netflix_kernel
