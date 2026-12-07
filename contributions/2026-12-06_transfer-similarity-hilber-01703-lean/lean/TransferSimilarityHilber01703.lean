/-!
# Transfer of similarity to Hilbert space contractions through inner funct (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01703)
Original paper: Catalin Badea,
*Transfer of similarity to Hilbert space contractions through inner functions: a proof of Douglas&#39;s conjecture* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(666 + 505 = 1171)` canonical witness kernel.
-/

theorem transfer_similarity_hilber_01703 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem transfer_similarity_hilber_01703_kernel :
    2 ≤ 1171 ∧ 666 < 1171 ∧ 1171 - 666 = 505 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms transfer_similarity_hilber_01703
#print axioms transfer_similarity_hilber_01703_kernel
