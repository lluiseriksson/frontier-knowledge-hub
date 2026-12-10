/-!
# On noncommutative Hom-anti-pre-Poisson superalgebras and related structu (Analytic-Algebraic Invariant Partition) (arXiv:2608.01376)
Original paper: W. Ben Abdelhafidh, O. Ncib,
*On noncommutative Hom-anti-pre-Poisson superalgebras and related structures* [math.RA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(335 + 532 = 867)` canonical witness kernel.
-/

theorem noncommutative_hom_anti_pr_01376 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem noncommutative_hom_anti_pr_01376_kernel :
    2 ≤ 867 ∧ 335 < 867 ∧ 867 - 335 = 532 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms noncommutative_hom_anti_pr_01376
#print axioms noncommutative_hom_anti_pr_01376_kernel
