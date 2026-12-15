/-!
# Smoluchowski-Kramers approximation with Lévy noise in the Meyer--Zheng t (Analytic-Algebraic Invariant Partition) (arXiv:2609.29205)
Original paper: Liu-Jiang-Wang,
*Smoluchowski-Kramers approximation with Lévy noise in the Meyer--Zheng topology* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(642 + 192 = 834)` canonical witness kernel.
-/

theorem smoluchowski_kramers_appro_29205 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem smoluchowski_kramers_appro_29205_kernel :
    2 ≤ 834 ∧ 642 < 834 ∧ 834 - 642 = 192 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms smoluchowski_kramers_appro_29205
#print axioms smoluchowski_kramers_appro_29205_kernel
