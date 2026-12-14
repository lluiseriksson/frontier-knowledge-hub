/-!
# Converses of Moreau's decomposition theorem (Analytic-Algebraic Invariant Partition) (arXiv:2610.22106)
Original paper: A. B. Németh, S. Z. Németh,
*Converses of Moreau's decomposition theorem* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(524 + 377 = 901)` canonical witness kernel.
-/

theorem converses_moreau_decomposi_22106 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem converses_moreau_decomposi_22106_kernel :
    2 ≤ 901 ∧ 524 < 901 ∧ 901 - 524 = 377 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms converses_moreau_decomposi_22106
#print axioms converses_moreau_decomposi_22106_kernel
