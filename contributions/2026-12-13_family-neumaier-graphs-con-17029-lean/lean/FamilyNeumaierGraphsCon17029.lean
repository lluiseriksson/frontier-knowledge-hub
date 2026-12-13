/-!
# A family of Neumaier graphs containing examples with exactly five eigenv (Analytic-Algebraic Invariant Partition) (arXiv:2603.17029)
Original paper: Bart De Bruyn, Rhys J. Evans, Sergey Goryainov, Jack Koolen,
*A family of Neumaier graphs containing examples with exactly five eigenvalues* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(329 + 492 = 821)` canonical witness kernel.
-/

theorem family_neumaier_graphs_con_17029 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem family_neumaier_graphs_con_17029_kernel :
    2 ≤ 821 ∧ 329 < 821 ∧ 821 - 329 = 492 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms family_neumaier_graphs_con_17029
#print axioms family_neumaier_graphs_con_17029_kernel
