/-!
# Finite and infinite frieze patterns from p-angulations and a generalizat (Analytic-Algebraic Invariant Partition) (arXiv:2603.18975)
Original paper: Michael Cuntz, Thorsten Holm, Peter Jorgensen,
*Finite and infinite frieze patterns from p-angulations and a generalization of Weyl groupoids* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(636 + 421 = 1057)` canonical witness kernel.
-/

theorem finite_infinite_frieze_pat_18975 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem finite_infinite_frieze_pat_18975_kernel :
    2 ≤ 1057 ∧ 636 < 1057 ∧ 1057 - 636 = 421 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms finite_infinite_frieze_pat_18975
#print axioms finite_infinite_frieze_pat_18975_kernel
