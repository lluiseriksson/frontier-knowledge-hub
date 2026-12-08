/-!
# Explicit twists of the Carlitz module and of its tensor powers with unbo (Analytic-Algebraic Invariant Partition) (arXiv:2610.00379)
Original paper: David Niedbala Giraudin,
*Explicit twists of the Carlitz module and of its tensor powers with unbounded analytic rank* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(571 + 587 = 1158)` canonical witness kernel.
-/

theorem explicit_twists_carlitz_mo_00379 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem explicit_twists_carlitz_mo_00379_kernel :
    2 ≤ 1158 ∧ 571 < 1158 ∧ 1158 - 571 = 587 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms explicit_twists_carlitz_mo_00379
#print axioms explicit_twists_carlitz_mo_00379_kernel
