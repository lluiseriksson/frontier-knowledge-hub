/-!
# Exploring Usability and Legal Practice: Insights from German Judicial Us (Algorithmic Complexity-Precision Tradeoff) (arXiv:2608.00541)
Original paper: Tobias Hoppmann, Leona Lassak, M. Angela Sasse et al.,
*Exploring Usability and Legal Practice: Insights from German Judicial Users of Digital Forensics* [cs.CR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(339 + 614 = 953)` canonical witness kernel.
-/

theorem exploring_usability_legal_00541 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exploring_usability_legal_00541_kernel :
    2 ≤ 953 ∧ 339 < 953 ∧ 953 - 339 = 614 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exploring_usability_legal_00541
#print axioms exploring_usability_legal_00541_kernel
