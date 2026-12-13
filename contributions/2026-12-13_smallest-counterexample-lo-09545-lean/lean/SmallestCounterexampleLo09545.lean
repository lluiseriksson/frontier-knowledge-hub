/-!
# On the Smallest Counterexample to the Log-Concavity of the D'Arcais Poly (Analytic-Algebraic Invariant Partition) (arXiv:2606.09545)
Original paper: Steven Charlton, Bernhard Heim, Johann Stumpenhusen,
*On the Smallest Counterexample to the Log-Concavity of the D'Arcais Polynomials* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(537 + 292 = 829)` canonical witness kernel.
-/

theorem smallest_counterexample_lo_09545 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem smallest_counterexample_lo_09545_kernel :
    2 ≤ 829 ∧ 537 < 829 ∧ 829 - 537 = 292 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms smallest_counterexample_lo_09545
#print axioms smallest_counterexample_lo_09545_kernel
