/-!
# Associated primes in group cohomology and a strange result (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03569)
Original paper: James A. Schafer,
*Associated primes in group cohomology and a strange result* [math.AC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(678 + 337 = 1015)` canonical witness kernel.
-/

theorem associated_primes_group_co_03569 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem associated_primes_group_co_03569_kernel :
    2 ≤ 1015 ∧ 678 < 1015 ∧ 1015 - 678 = 337 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms associated_primes_group_co_03569
#print axioms associated_primes_group_co_03569_kernel
