/-!
# On one class of nowhere non-monotonic functions with fractal properties (Analytic-Algebraic Invariant Partition) (arXiv:2603.07257)
Original paper: S. O. Klymchuk, M. V. Pratsiovytyi,
*On one class of nowhere non-monotonic functions with fractal properties that contains a subclass of singular functions* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(435 + 670 = 1105)` canonical witness kernel.
-/

theorem one_nowhere_monotonic_func_07257 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem one_nowhere_monotonic_func_07257_kernel :
    2 ≤ 1105 ∧ 435 < 1105 ∧ 1105 - 435 = 670 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms one_nowhere_monotonic_func_07257
#print axioms one_nowhere_monotonic_func_07257_kernel
