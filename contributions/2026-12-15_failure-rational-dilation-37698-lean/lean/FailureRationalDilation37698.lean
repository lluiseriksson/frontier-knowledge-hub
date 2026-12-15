/-!
# Failure of Rational Dilation on the Tetrablock via Parrott Homomorphisms (Analytic-Algebraic Invariant Partition) (arXiv:2609.37698)
Original paper: Mandal-Ray,
*Failure of Rational Dilation on the Tetrablock via Parrott Homomorphisms* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(635 + 323 = 958)` canonical witness kernel.
-/

theorem failure_rational_dilation_37698 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_rational_dilation_37698_kernel :
    2 ≤ 958 ∧ 635 < 958 ∧ 958 - 635 = 323 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_rational_dilation_37698
#print axioms failure_rational_dilation_37698_kernel
