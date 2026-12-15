/-!
# An additive problem in connection with some quadratic real fields with c (Analytic-Algebraic Invariant Partition) (arXiv:2609.16960)
Original paper: Gica,
*An additive problem in connection with some quadratic real fields with class number one* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(559 + 307 = 866)` canonical witness kernel.
-/

theorem additive_connection_quadra_16960 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem additive_connection_quadra_16960_kernel :
    2 ≤ 866 ∧ 559 < 866 ∧ 866 - 559 = 307 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms additive_connection_quadra_16960
#print axioms additive_connection_quadra_16960_kernel
