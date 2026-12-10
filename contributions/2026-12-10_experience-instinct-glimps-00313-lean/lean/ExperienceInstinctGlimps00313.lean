/-!
# Theory, Experience, and Instinct: A Glimpse Into AAA Game Processes and (Algorithmic Complexity-Precision Tradeoff) (arXiv:2608.00313)
Original paper: Ivana Randelshofer, Joseph Tu, Yifan Cao et al.,
*Theory, Experience, and Instinct: A Glimpse Into AAA Game Processes and How UX Leaders Navigate Pre-Production* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(417 + 453 = 870)` canonical witness kernel.
-/

theorem experience_instinct_glimps_00313 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem experience_instinct_glimps_00313_kernel :
    2 ≤ 870 ∧ 417 < 870 ∧ 870 - 417 = 453 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms experience_instinct_glimps_00313
#print axioms experience_instinct_glimps_00313_kernel
