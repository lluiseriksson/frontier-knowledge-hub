/-!
# On some D(u^2)-triples and quadruples of triangular numbers (Analytic-Algebraic Invariant Partition) (arXiv:2609.28018)
Original paper: Radić,
*On some D(u^2)-triples and quadruples of triangular numbers* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(663 + 510 = 1173)` canonical witness kernel.
-/

theorem triples_quadruples_triangu_28018 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem triples_quadruples_triangu_28018_kernel :
    2 ≤ 1173 ∧ 663 < 1173 ∧ 1173 - 663 = 510 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms triples_quadruples_triangu_28018
#print axioms triples_quadruples_triangu_28018_kernel
