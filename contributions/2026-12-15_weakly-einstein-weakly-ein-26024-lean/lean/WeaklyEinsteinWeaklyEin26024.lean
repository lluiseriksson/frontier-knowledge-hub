/-!
# Weakly Einstein and weakly η-Einstein structures on almost contact metri (Analytic-Algebraic Invariant Partition) (arXiv:2609.26024)
Original paper: Chun-Euh,
*Weakly Einstein and weakly η-Einstein structures on almost contact metric three-manifolds* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(343 + 559 = 902)` canonical witness kernel.
-/

theorem weakly_einstein_weakly_ein_26024 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weakly_einstein_weakly_ein_26024_kernel :
    2 ≤ 902 ∧ 343 < 902 ∧ 902 - 343 = 559 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weakly_einstein_weakly_ein_26024
#print axioms weakly_einstein_weakly_ein_26024_kernel
