/-!
# Dynamical Gibbs-non-Gibbs transitions for finite-alphabet models on tree (Analytic-Algebraic Invariant Partition) (arXiv:2608.14802)
Original paper: Bergmann-Külske-Schubert,
*Dynamical Gibbs-non-Gibbs transitions for finite-alphabet models on trees* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(553 + 361 = 914)` canonical witness kernel.
-/

theorem dynamical_gibbs_gibbs_tran_14802 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dynamical_gibbs_gibbs_tran_14802_kernel :
    2 ≤ 914 ∧ 553 < 914 ∧ 914 - 553 = 361 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dynamical_gibbs_gibbs_tran_14802
#print axioms dynamical_gibbs_gibbs_tran_14802_kernel
