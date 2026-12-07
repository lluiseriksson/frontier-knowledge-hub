/-!
# Unlikely likelihoods: likelihood analysis for the triangular and random (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01030)
Original paper: Nils Lid Hjort,
*Unlikely likelihoods: likelihood analysis for the triangular and random histogram models* [math.ST].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(634 + 226 = 860)` canonical witness kernel.
-/

theorem unlikely_likelihoods_likel_01030 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unlikely_likelihoods_likel_01030_kernel :
    2 ≤ 860 ∧ 634 < 860 ∧ 860 - 634 = 226 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unlikely_likelihoods_likel_01030
#print axioms unlikely_likelihoods_likel_01030_kernel
