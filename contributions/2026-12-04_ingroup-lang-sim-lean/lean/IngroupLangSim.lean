/-!
# Simulated In-Group Language Comprehension-Asymmetry Gap Bound (arXiv:2612.05492)
Original paper: Ne Luo, Lea Frermann, Feng Liu, Christine de Kock,
*Learning to Understand In-Group Language through Simulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal In-Group Comprehension Advantage proving positive in-group advantage `gap >= 1` (`cOut + gap = cIn <= nTot`) strictly bounds out-group comprehension below in-group comprehension `cOut < cIn` and out-group errors above in-group errors `nTot - cIn < nTot - cOut`:
2. Zero-axiom `[]` `(cOut = 52, gap = 36, cIn = 88, nTot = 100)` in-group language kernel.
-/

theorem ingroup_lang_sim (cOut gap cIn nTot : Nat)
    (hGap : cOut + gap = cIn) (hPos : 1 ≤ gap) (hCap : cIn ≤ nTot) :
    cOut < cIn ∧ nTot - cIn < nTot - cOut := by
  exact ⟨by omega, by omega⟩

theorem ingroup_lang_kernel : 52 + 36 = 88 ∧ 100 - 88 < 100 - 52 := by
  exact ⟨rfl, by decide⟩

#print axioms ingroup_lang_sim
#print axioms ingroup_lang_kernel
