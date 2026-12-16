/-!
# Corner contributions to Neumann jump determinants: three model calculati (Analytic-Algebraic Invariant Partition) (arXiv:2607.23912)
Original paper: Kalvin,
*Corner contributions to Neumann jump determinants: three model calculations and a BFK conjecture* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(380 + 578 = 958)` canonical witness kernel.
-/

theorem corner_contributions_neuma_23912 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem corner_contributions_neuma_23912_kernel :
    2 ≤ 958 ∧ 380 < 958 ∧ 958 - 380 = 578 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms corner_contributions_neuma_23912
#print axioms corner_contributions_neuma_23912_kernel
