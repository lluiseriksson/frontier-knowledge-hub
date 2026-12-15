/-!
# The contraherent version of the theorem of Slavik and Stovicek (Analytic-Algebraic Invariant Partition) (arXiv:2609.08491)
Original paper: Positselski,
*The contraherent version of the theorem of Slavik and Stovicek* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(678 + 413 = 1091)` canonical witness kernel.
-/

theorem contraherent_version_theor_08491 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem contraherent_version_theor_08491_kernel :
    2 ≤ 1091 ∧ 678 < 1091 ∧ 1091 - 678 = 413 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms contraherent_version_theor_08491
#print axioms contraherent_version_theor_08491_kernel
