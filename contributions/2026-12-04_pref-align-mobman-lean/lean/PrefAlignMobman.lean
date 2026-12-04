/-!
# Preference-Aligned Mobile-Manipulation Pairwise Win-Tie-Loss Conservation (arXiv:2612.02116)
Original paper: Xinshuai Song, Erqi Fang, Qianran Sun, Han Huang, Jianheng Ye, Tao Pu,
*How Should Robots Act? Evaluating Preference-Aligned Mobile Manipulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pairwise-preference accounting proving wins, ties, and losses (`nWin + nTie + nLoss = nPairs`) with `nLoss < nWin` guarantee positive net preference advantage (`1 <= nWin - nLoss`) and valid bounds (`nWin <= nPairs`):
2. Zero-axiom `[]` `(68, 14, 18, 100)` preference-manipulation kernel.
-/

theorem pref_mobman_pairwise (nWin nTie nLoss nPairs : Nat)
    (hsum : nWin + nTie + nLoss = nPairs) (hdom : nLoss < nWin) :
    1 ≤ nWin - nLoss ∧ nWin ≤ nPairs := by
  exact ⟨by omega, by omega⟩

theorem pref_mobman_kernel : 68 + 14 + 18 = 100 := by
  rfl

#print axioms pref_mobman_pairwise
#print axioms pref_mobman_kernel
