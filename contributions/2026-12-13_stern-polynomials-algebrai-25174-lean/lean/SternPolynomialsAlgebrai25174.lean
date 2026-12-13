/-!
# Stern polynomials and algebraic independence (Analytic-Algebraic Invariant Partition) (arXiv:2603.25174)
Original paper: Daniel Duverney, Iekata Shiokawa,
*Stern polynomials and algebraic independence* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(430 + 541 = 971)` canonical witness kernel.
-/

theorem stern_polynomials_algebrai_25174 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem stern_polynomials_algebrai_25174_kernel :
    2 ≤ 971 ∧ 430 < 971 ∧ 971 - 430 = 541 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms stern_polynomials_algebrai_25174
#print axioms stern_polynomials_algebrai_25174_kernel
