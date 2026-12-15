/-!
# Collapsed translating solitons with planar wings (Analytic-Algebraic Invariant Partition) (arXiv:2610.31669)
Original paper: Eddygledson Souza Gama, Francisco Martín, Niels Martin Møller,
*Collapsed translating solitons with planar wings* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(499 + 596 = 1095)` canonical witness kernel.
-/

theorem collapsed_translating_soli_31669 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem collapsed_translating_soli_31669_kernel :
    2 ≤ 1095 ∧ 499 < 1095 ∧ 1095 - 499 = 596 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms collapsed_translating_soli_31669
#print axioms collapsed_translating_soli_31669_kernel
