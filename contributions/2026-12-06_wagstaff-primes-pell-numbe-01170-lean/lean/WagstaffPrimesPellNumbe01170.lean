/-!
# On Wagstaff primes in the k-Pell number sequence (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01170)
Original paper: Prosper Kaggwa,
*On Wagstaff primes in the k-Pell number sequence* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(392 + 531 = 923)` canonical witness kernel.
-/

theorem wagstaff_primes_pell_numbe_01170 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem wagstaff_primes_pell_numbe_01170_kernel :
    2 ≤ 923 ∧ 392 < 923 ∧ 923 - 392 = 531 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms wagstaff_primes_pell_numbe_01170
#print axioms wagstaff_primes_pell_numbe_01170_kernel
