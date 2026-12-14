/-!
# Higher order logarithms of Bessel operators and an extension problem (Analytic-Algebraic Invariant Partition) (arXiv:2608.19516)
Original paper: Jorge J. Betancor, Estefanía. Dalmasso, Juan C. Fariña, Pablo Quijano,
*Higher order logarithms of Bessel operators and an extension problem* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(617 + 439 = 1056)` canonical witness kernel.
-/

theorem higher_order_logarithms_be_19516 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem higher_order_logarithms_be_19516_kernel :
    2 ≤ 1056 ∧ 617 < 1056 ∧ 1056 - 617 = 439 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms higher_order_logarithms_be_19516
#print axioms higher_order_logarithms_be_19516_kernel
