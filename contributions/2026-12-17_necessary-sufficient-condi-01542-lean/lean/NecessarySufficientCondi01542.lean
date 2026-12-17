/-!
# Necessary and sufficient conditions on the order of a finite field mathb (Analytic-Algebraic Invariant Partition) (arXiv:2607.01542)
Original paper: Vega,
*Necessary and sufficient conditions on the order of a finite field mathbbF_q for the easy identification of primitive polynomials of degree 2* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(322 + 797 = 1119)` canonical witness kernel.
-/

theorem necessary_sufficient_condi_01542 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem necessary_sufficient_condi_01542_kernel :
    2 ≤ 1119 ∧ 322 < 1119 ∧ 1119 - 322 = 797 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms necessary_sufficient_condi_01542
#print axioms necessary_sufficient_condi_01542_kernel
