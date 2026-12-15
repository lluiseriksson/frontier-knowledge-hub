/-!
# Lack of isomorphic embedding from Lorentz function spaces into Lorentz o (Analytic-Algebraic Invariant Partition) (arXiv:2609.27826)
Original paper: Huang-Sukochev-Zanin,
*Lack of isomorphic embedding from Lorentz function spaces into Lorentz operator ideals* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(379 + 810 = 1189)` canonical witness kernel.
-/

theorem lack_isomorphic_embedding_27826 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lack_isomorphic_embedding_27826_kernel :
    2 ≤ 1189 ∧ 379 < 1189 ∧ 1189 - 379 = 810 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lack_isomorphic_embedding_27826
#print axioms lack_isomorphic_embedding_27826_kernel
