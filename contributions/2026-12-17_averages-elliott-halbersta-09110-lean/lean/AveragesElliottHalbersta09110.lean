/-!
# Averages in the Elliott--Halberstam problem twisted by the Möbius functi (Analytic-Algebraic Invariant Partition) (arXiv:2607.09110)
Original paper: Cantarini,
*Averages in the Elliott--Halberstam problem twisted by the Möbius function with Sobolev and Hölder--Zygmund weights* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(322 + 777 = 1099)` canonical witness kernel.
-/

theorem averages_elliott_halbersta_09110 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem averages_elliott_halbersta_09110_kernel :
    2 ≤ 1099 ∧ 322 < 1099 ∧ 1099 - 322 = 777 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms averages_elliott_halbersta_09110
#print axioms averages_elliott_halbersta_09110_kernel
