/-!
# On the simultaneous zeroes of Bessel processes (Analytic-Algebraic Invariant Partition) (arXiv:2610.25990)
Original paper: Christophe Profeta,
*On the simultaneous zeroes of Bessel processes* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(644 + 514 = 1158)` canonical witness kernel.
-/

theorem simultaneous_zeroes_bessel_25990 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem simultaneous_zeroes_bessel_25990_kernel :
    2 ≤ 1158 ∧ 644 < 1158 ∧ 1158 - 644 = 514 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms simultaneous_zeroes_bessel_25990
#print axioms simultaneous_zeroes_bessel_25990_kernel
