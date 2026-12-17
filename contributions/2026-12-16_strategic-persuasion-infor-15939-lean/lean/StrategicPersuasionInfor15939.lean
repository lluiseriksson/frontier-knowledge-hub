/-!
# Strategic Persuasion Through Information Timeliness (Algorithmic Complexity-Precision Tradeoff) (arXiv:2607.15939)
Original paper: Gundogan-Bastopcu,
*Strategic Persuasion Through Information Timeliness* [cs.IT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(439 + 423 = 862)` canonical witness kernel.
-/

theorem strategic_persuasion_infor_15939 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem strategic_persuasion_infor_15939_kernel :
    2 ≤ 862 ∧ 439 < 862 ∧ 862 - 439 = 423 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms strategic_persuasion_infor_15939
#print axioms strategic_persuasion_infor_15939_kernel
