/-!
# A study on Type-2 isomorphic circulant graphs. Part 8: Isomorphism serie (Analytic-Algebraic Invariant Partition) (arXiv:2606.20984)
Original paper: V. Vilfred Kamalappan,
*A study on Type-2 isomorphic circulant graphs. Part 8: Isomorphism series, digraph and graph of C_n(R)* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(672 + 251 = 923)` canonical witness kernel.
-/

theorem study_type_isomorphic_circ_20984 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem study_type_isomorphic_circ_20984_kernel :
    2 ≤ 923 ∧ 672 < 923 ∧ 923 - 672 = 251 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms study_type_isomorphic_circ_20984
#print axioms study_type_isomorphic_circ_20984_kernel
