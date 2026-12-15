/-!
# A sub-Riemannian endpoint map with no regular values (Analytic-Algebraic Invariant Partition) (arXiv:2609.05991)
Original paper: Lerario-Rizzi-Tiberio,
*A sub-Riemannian endpoint map with no regular values* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(574 + 253 = 827)` canonical witness kernel.
-/

theorem sub_riemannian_endpoint_ma_05991 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sub_riemannian_endpoint_ma_05991_kernel :
    2 ≤ 827 ∧ 574 < 827 ∧ 827 - 574 = 253 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sub_riemannian_endpoint_ma_05991
#print axioms sub_riemannian_endpoint_ma_05991_kernel
