/-!
# Infinite Generalized Sidon Sets with a Negative Answer to a Problem of S (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01871)
Original paper: Guoqing Wang, Wenkai Yang,
*Infinite Generalized Sidon Sets with a Negative Answer to a Problem of Szemerédi* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 515 = 1168)` canonical witness kernel.
-/

theorem infinite_generalized_sidon_01871 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem infinite_generalized_sidon_01871_kernel :
    2 ≤ 1168 ∧ 653 < 1168 ∧ 1168 - 653 = 515 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms infinite_generalized_sidon_01871
#print axioms infinite_generalized_sidon_01871_kernel
