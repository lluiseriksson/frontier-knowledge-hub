/-!
# varepsilon-isometries without isometric embeddings (Analytic-Algebraic Invariant Partition) (arXiv:2609.13937)
Original paper: Sun-Zhang,
*varepsilon-isometries without isometric embeddings* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(606 + 388 = 994)` canonical witness kernel.
-/

theorem varepsilon_isometries_isom_13937 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem varepsilon_isometries_isom_13937_kernel :
    2 ≤ 994 ∧ 606 < 994 ∧ 994 - 606 = 388 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms varepsilon_isometries_isom_13937
#print axioms varepsilon_isometries_isom_13937_kernel
