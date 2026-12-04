/-!
# Scarce-Label GitHub Issue Classification Labeled-Minority Pool Conservation (arXiv:2612.04975)
Original paper: Yasaman Abedini, Shahab Hosseini Moghaddam, Mohammad Mahdi Akbar, Leila Sadat Alavi Tabatabaie,
*When Labels Are Scarce: Rethinking GitHub Issue Classification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Scarce-Label Minority Bound proving that when labeled issues `nLab` plus unlabeled issues `nUnlab` equal `nTot` with `nLab <= nUnlab`, labeled issues comprise at most half the repository `2 * nLab <= nTot`:
2. Zero-axiom `[]` `(50, 950, 1000)` scarce-label issue kernel.
-/

theorem scarce_gh_issue (nLab nUnlab nTot : Nat)
    (hPool : nLab + nUnlab = nTot) (hSc : nLab ≤ nUnlab) :
    2 * nLab ≤ nTot ∧ nTot - nLab = nUnlab := by
  exact ⟨by omega, by omega⟩

theorem scarce_gh_kernel : 50 + 950 = 1000 ∧ 2 * 50 ≤ 1000 := by
  exact ⟨rfl, by decide⟩

#print axioms scarce_gh_issue
#print axioms scarce_gh_kernel
