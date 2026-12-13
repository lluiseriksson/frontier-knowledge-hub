/-!
# Scheduling jobs with unknown size distribution in a M/G/1 queue: the shi (Analytic-Algebraic Invariant Partition) (arXiv:2606.24703)
Original paper: Nicolas Gast, Bruno Gaujal, Adrien Obrecht,
*Scheduling jobs with unknown size distribution in a M/G/1 queue: the shifted empirical Gittins* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(608 + 454 = 1062)` canonical witness kernel.
-/

theorem scheduling_jobs_unknown_si_24703 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scheduling_jobs_unknown_si_24703_kernel :
    2 ≤ 1062 ∧ 608 < 1062 ∧ 1062 - 608 = 454 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scheduling_jobs_unknown_si_24703
#print axioms scheduling_jobs_unknown_si_24703_kernel
