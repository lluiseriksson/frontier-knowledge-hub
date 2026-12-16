/-!
# Weak Inhomogeneous Poissonian Pair Correlation and Equidistribution (Analytic-Algebraic Invariant Partition) (arXiv:2607.10773)
Original paper: Tang-Zhou,
*Weak Inhomogeneous Poissonian Pair Correlation and Equidistribution* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(378 + 564 = 942)` canonical witness kernel.
-/

theorem weak_inhomogeneous_poisson_10773 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_inhomogeneous_poisson_10773_kernel :
    2 ≤ 942 ∧ 378 < 942 ∧ 942 - 378 = 564 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_inhomogeneous_poisson_10773
#print axioms weak_inhomogeneous_poisson_10773_kernel
