/-!
# AtlasEdit Sparse Weight Update Parameter Bound (arXiv:2612.00475)
Original paper: Dayong Ren, Piaopiao Yu,
*AtlasEdit: From Adaptation Knowledge to Sparse Weight Updates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sparse Weight-Update Cardinality Bound proving nonzero frozen weights `nFrozen >= 1` under `nActive + nFrozen = nTotal` guarantees `nActive < nTotal`:
2. Zero-axiom `[]` `(50, 950, 1000)` AtlasEdit kernel.
-/

theorem atlasedit_sparse_upd (nActive nFrozen nTotal : Nat)
    (hPart : nActive + nFrozen = nTotal) (hFrz : 1 ≤ nFrozen) :
    nActive < nTotal := by
  omega

theorem atlasedit_sparse_kernel : 50 + 950 = 1000 ∧ 50 < 1000 := by
  exact ⟨rfl, by decide⟩

#print axioms atlasedit_sparse_upd
#print axioms atlasedit_sparse_kernel
