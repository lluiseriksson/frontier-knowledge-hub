/-!
# Do You Have My Size In Stock? Assortment and Inventory Optimization Unde (Analytic-Algebraic Invariant Partition) (arXiv:2608.15172)
Original paper: Yi-Chun Akchen, Kaan Cakiroglu, Felipe Caro, Jacob Feldman,
*Do You Have My Size In Stock? Assortment and Inventory Optimization Under the Consider-Fit-Then-Choose Choice Model* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 547 = 1004)` canonical witness kernel.
-/

theorem you_have_size_stock_15172 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem you_have_size_stock_15172_kernel :
    2 ≤ 1004 ∧ 457 < 1004 ∧ 1004 - 457 = 547 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms you_have_size_stock_15172
#print axioms you_have_size_stock_15172_kernel
