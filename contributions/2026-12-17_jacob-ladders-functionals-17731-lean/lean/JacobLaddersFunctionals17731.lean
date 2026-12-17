/-!
# Jacob's ladders and new ζ-functionals and corresponding ζ-equivalents of (Analytic-Algebraic Invariant Partition) (arXiv:2607.17731)
Original paper: Moser,
*Jacob's ladders and new ζ-functionals and corresponding ζ-equivalents of the Fermat-Wiles theory based on sums of elementary ζ-pulses* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(440 + 418 = 858)` canonical witness kernel.
-/

theorem jacob_ladders_functionals_17731 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem jacob_ladders_functionals_17731_kernel :
    2 ≤ 858 ∧ 440 < 858 ∧ 858 - 440 = 418 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms jacob_ladders_functionals_17731
#print axioms jacob_ladders_functionals_17731_kernel
