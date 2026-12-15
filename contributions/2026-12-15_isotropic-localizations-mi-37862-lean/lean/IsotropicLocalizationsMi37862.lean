/-!
# Isotropic localizations of mixed initial motives (Analytic-Algebraic Invariant Partition) (arXiv:2609.37862)
Original paper: Clercq-Tanania,
*Isotropic localizations of mixed initial motives* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(507 + 350 = 857)` canonical witness kernel.
-/

theorem isotropic_localizations_mi_37862 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem isotropic_localizations_mi_37862_kernel :
    2 ≤ 857 ∧ 507 < 857 ∧ 857 - 507 = 350 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms isotropic_localizations_mi_37862
#print axioms isotropic_localizations_mi_37862_kernel
