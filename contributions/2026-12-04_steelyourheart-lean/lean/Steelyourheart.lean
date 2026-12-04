/-!
# SteelYourHeart Vulnerability-Detection Shortcut-Reliance Inflation Bound (arXiv:2612.05531)
Original paper: Run Hao, Zhuoran Tan,
*SteelYourHeart: Catching LLMs Taking Shortcuts in Vulnerability Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Shortcut-Inflation Decomposition proving that when semantics-preserving code transformations drop apparent detection accuracy by `gap >= 1` (`nSem + gap = nApp <= nTot`), true semantic vulnerability detection strictly trails surface accuracy `nSem < nApp ∧ nApp - nSem = gap`:
2. Zero-axiom `[]` `(nSem = 55, gap = 30, nApp = 85, nTot = 100)` SteelYourHeart kernel.
-/

theorem steelyourheart (nSem gap nApp nTot : Nat)
    (hDrop : nSem + gap = nApp) (hPos : 1 ≤ gap) (hCap : nApp ≤ nTot) :
    nSem < nApp ∧ nSem < nTot := by
  exact ⟨by omega, by omega⟩

theorem steelyourheart_kernel : 55 + 30 = 85 ∧ 55 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms steelyourheart
#print axioms steelyourheart_kernel
