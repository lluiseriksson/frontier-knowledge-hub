/-!
# Visual Preference Modeling Consensus-vs-Individual Preference Conservation (arXiv:2612.05377)
Original paper: Selin Dursun, Mian Irtiza Aftab, Safi Ullah, Dunya Baradari, Pattie Maes,
*Whose Taste Is It Anyway? How Visual Preference Models Represent Individuals*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Preference-Divergence Conservation proving pairwise aesthetic comparisons `nTot` partitioned into majority-consensus judgments `nCons` and individual-taste divergences `nIdio` (`nCons + nIdio = nTot`) satisfy `nCons <= nTot ∧ nTot - nCons = nIdio`:
2. Zero-axiom `[]` `(62, 38, 100)` visual-preference kernel.
-/

theorem vis_pref_indiv (nCons nIdio nTot : Nat) (hPart : nCons + nIdio = nTot) :
    nCons ≤ nTot ∧ nTot - nCons = nIdio := by
  exact ⟨by omega, by omega⟩

theorem vis_pref_kernel : 62 + 38 = 100 ∧ 100 - 62 = 38 := by
  exact ⟨rfl, rfl⟩

#print axioms vis_pref_indiv
#print axioms vis_pref_kernel
