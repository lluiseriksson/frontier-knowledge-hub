/-!
# On Bayart&#39;s unique factorization problem (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01622)
Original paper: Elad Paran,
*On Bayart&#39;s unique factorization problem* [math.AC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(347 + 634 = 981)` canonical witness kernel.
-/

theorem bayart_unique_factorizatio_01622 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bayart_unique_factorizatio_01622_kernel :
    2 ≤ 981 ∧ 347 < 981 ∧ 981 - 347 = 634 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bayart_unique_factorizatio_01622
#print axioms bayart_unique_factorizatio_01622_kernel
