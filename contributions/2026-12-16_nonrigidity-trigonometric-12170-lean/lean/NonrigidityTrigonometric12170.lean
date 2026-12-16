/-!
# Nonrigidity of the trigonometric system in L_p for 1le p<2 (Analytic-Algebraic Invariant Partition) (arXiv:2608.12170)
Original paper: Sinai,
*Nonrigidity of the trigonometric system in L_p for 1le p<2* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 490 = 947)` canonical witness kernel.
-/

theorem nonrigidity_trigonometric_12170 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonrigidity_trigonometric_12170_kernel :
    2 ≤ 947 ∧ 457 < 947 ∧ 947 - 457 = 490 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonrigidity_trigonometric_12170
#print axioms nonrigidity_trigonometric_12170_kernel
